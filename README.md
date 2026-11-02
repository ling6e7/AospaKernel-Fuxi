<div align="center">

# AOSPA · Fuxi Kernel

Linux 5.15 for the Xiaomi 13 (`fuxi`), built for AOSPA

[![Build](https://github.com/SamrtinSinale/AOSPA-Fuxi/actions/workflows/build-kernelsu.yml/badge.svg?branch=KernelSU-Branch)](https://github.com/SamrtinSinale/AOSPA-Fuxi/actions/workflows/build-kernelsu.yml)
[![Kernel](https://img.shields.io/badge/kernel-5.15.185-0b7285?style=flat-square)](#)
[![Root](https://img.shields.io/badge/root-BakaSU%20%7C%20FinaSU-2f9e44?style=flat-square)](#)

**English** · [简体中文](README.zh-CN.md)

</div>

## Features

- **FUSE zero-width guard** — rejects lookups whose name contains `Default_Ignorable_Code_Point`
- **ZRAM LZ4KD** — LZ4KD compressor, zram backend entry, locked default compressor
- **Network tweaks** — BBRv3, IPSet up to 65534, FQ / FQ_CODEL / CAKE, WireGuard, CIFS
- **SUSFS** — kernel side from `simonpunk/susfs4ksu`
- **ReKernel-X** — driver sources cloned at build time

## Branches

| Branch | Root manager | Hook backend |
| :-- | :-- | :-- |
| `KernelSU-Branch` | BakaSU or FinaSU | SUSFS Inline with SUSFS, Tracepoint without |
| `FolkPatch-Build` | KernelPatch / APatch | patched by `kptools` |

## Build

Actions → **Build Kernel · KernelSU** → *Run workflow*

| Input | Values |
| :-- | :-- |
| Root manager | `BakaSU`, `FinaSU` |
| SUSFS | on / off |
| ZRAM LZ4KD compressor | on / off |
| Network tweaks | on / off |
| FUSE zero-width guard | on / off |
| ReKernel branch | `main`, `dev`, `upstream/main`, `upstream/v9.2` |

Output: `Fuxi-<manager>-<date>.zip`, released as `<manager>-Build-<date>-<run>`.

FinaSU builds inject the manager signing certificate into the second trust slot, declared as a release key (`KSU_SECOND_SIGNATURE_RELEASE=1`). Preinit is required.

## Flash

Flash the AnyKernel3 zip, then reboot. The kernel reports `5.15.185-AOSPA-BY@Samrtin`.

## Verify

```sh
uname -a
cat /sys/block/zram0/comp_algorithm
cat /proc/sys/net/ipv4/tcp_available_congestion_control
dmesg | grep -E "dispatcher installed|susfs is initialized"
```

## Troubleshooting

| Symptom | Fix |
| :-- | :-- |
| No root after flashing | rebuild with the matching manager, or reinstall the matching APK |
| Zygisk Next: `Could not connect to service!` | remove `ap`, `apd`, `fp` from `/data/adb`, then reboot |
| zram falls back to `lz4` | `echo 0 > /sys/module/zram/parameters/force_default_comp` |
| Manager reports a PR build | rebuild with `KSU_SECOND_SIGNATURE_RELEASE=1` |

## Credits

- [KernelSU](https://github.com/tiann/KernelSU)
- [BakaSU](https://github.com/Baka-SU/BakaSU)
- [FinaSU](https://github.com/LyraVoid/FinaSU)
- [susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
- [ReKernel-X](https://github.com/myflavor/ReKernel-X)
- [AnyKernel3](https://github.com/osm0sis/AnyKernel3)
- [Neutron-Toolchains](https://github.com/Neutron-Toolchains)
- [WildKernels](https://github.com/WildKernels/kernel_patches)

<div align="center"><sub>Not affiliated with Xiaomi or AOSPA.</sub></div>
