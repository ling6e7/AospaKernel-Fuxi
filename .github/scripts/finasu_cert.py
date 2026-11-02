#!/usr/bin/env python3
"""Print the APK signing certificate as "<size-hex> <sha256>" (v2/v3 signing block)."""
import struct, hashlib, sys

def main(path):
    data = open(path, "rb").read()
    i = data.rfind(b"APK Sig Block 42")
    if i <= 0:
        return 1
    end = i + 16
    size_end = struct.unpack("<Q", data[end - 24:end - 16])[0]
    block = data[end - 8 - size_end:end - 8]
    off, v2 = 8, None
    while off < len(block) - 8:
        ln = struct.unpack("<Q", block[off:off + 8])[0]
        pid = struct.unpack("<I", block[off + 8:off + 12])[0]
        if pid == 0x7109871a:
            v2 = block[off + 12:off + 8 + ln]
            break
        off += 8 + ln
    if v2 is None:
        return 1
    u32 = lambda b, o: struct.unpack("<I", b[o:o + 4])[0]
    o = 4
    o += 4
    o += 4                       # signed data length
    digests_len = u32(v2, o); o += 4 + digests_len
    o += 4                       # certificates sequence length
    cert_len = u32(v2, o); o += 4
    der = v2[o:o + cert_len]
    print(hex(len(der)), hashlib.sha256(der).hexdigest())
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
