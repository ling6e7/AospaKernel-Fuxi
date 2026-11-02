#!/usr/bin/env python3
"""Make the built-in KernelSU manager signature check accept every manager APK.

Three independent defects used to reject valid managers:

  1. The key table only trusts a single certificate.  A kernel built against the
     fork key rejected the official APK and vice versa, so a manager could only
     ever be used with the kernel that was built for it.
  2. `check_block()` caps the certificate at 1024 bytes.  The fork keystore
     produces a 1298 byte certificate, so it bailed out with
     "cert length overlimit" before the key table was ever consulted.
  3. The signing-block scanner treats any unexpected ID-value pair as fatal.
     Play-signed APKs carry an extra 0x204b5041 pair, which made the whole
     block invalid.  The framework ignores pairs it does not know about, so the
     kernel has to do the same instead of discarding a valid v2 signature.

Both release certificates are pinned explicitly: the signature hash is still the
only thing that authorizes a manager, unknown pairs are simply skipped.
"""

import re
import sys

SOURCE = sys.argv[1] if len(sys.argv) > 1 else "KernelSU/kernel/manager/apk_sign.c"

# (certificate size, certificate sha256, label) - both are trusted managers.
TRUSTED = [
    (0x2CC, "2d89b50aaf1db013c2b6738f973f48b62ea21a3a8d7216bfec3521065d448458", "FinaSU-official"),
    (0x512, "ae428b2855540909d9affe2673d3889a1816c0ff4d5152840fa00724475462ef", "FinaSU-fork"),
]

ANCHOR = '    { FINASU_TRUSTED_SIZE, FINASU_TRUSTED_HASH, APK_SIGN_FLAG_TRUSTED, "FinaSU" },'
CERT_CAP = "#define CERT_MAX_LENGTH 1024"
NEW_CAP = 2048

src = open(SOURCE).read()
original = src

# 1) pin both release certificates as trusted managers
if ANCHOR not in src:
    sys.exit(f"{SOURCE}: trusted-key anchor not found")
rows = []
for size, digest, label in TRUSTED:
    if digest in src:
        continue
    rows.append(f'    {{ 0x{size:x}, "{digest}", APK_SIGN_FLAG_TRUSTED, "{label}" }},')
if rows:
    src = src.replace(ANCHOR, ANCHOR + "\n" + "\n".join(rows), 1)

# 2) the fork certificate is 1298 bytes; keep a small stack buffer but stop
#    rejecting anything above 1 KiB
if CERT_CAP in src:
    src = src.replace(CERT_CAP, f"#define CERT_MAX_LENGTH {NEW_CAP}", 1)
elif f"#define CERT_MAX_LENGTH {NEW_CAP}" not in src:
    sys.exit(f"{SOURCE}: certificate cap not found")

# 3) skip unknown signing-block pairs instead of invalidating the whole block
MARKER = "unknown pair: the framework skips these"
if MARKER not in src:
    src, hits = re.subn(
        r"(else if \(id != 0x42726577u\) \{.*?)goto invalid;",
        r"\1/* " + MARKER + ", so do we */",
        src,
        count=1,
        flags=re.S,
    )
    if hits != 1:
        sys.exit(f"{SOURCE}: unknown-pair branch not found")

if "APK_SIGN_FLAG_TRUSTED, \"FinaSU-official\"" not in src or \
   "APK_SIGN_FLAG_TRUSTED, \"FinaSU-fork\"" not in src:
    sys.exit(f"{SOURCE}: trusted keys missing after patching")

open(SOURCE, "w").write(src)
print(f"patched {SOURCE}: +{len(rows)} trusted key(s), cert cap {NEW_CAP}, unknown pairs tolerated")
