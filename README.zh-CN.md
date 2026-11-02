<div align="center">

# AOSPA · Fuxi 内核

为 AOSPA 编译的小米 13（`fuxi`）Linux 5.15 内核

[![Build](https://github.com/SamrtinSinale/AOSPA-Fuxi/actions/workflows/build-kernelsu.yml/badge.svg?branch=KernelSU-Branch)](https://github.com/SamrtinSinale/AOSPA-Fuxi/actions/workflows/build-kernelsu.yml)
[![Kernel](https://img.shields.io/badge/kernel-5.15.185-0b7285?style=flat-square)](#)
[![Root](https://img.shields.io/badge/root-BakaSU%20%7C%20FinaSU-2f9e44?style=flat-square)](#)

[English](README.md) · **简体中文**

</div>

## 特性

- **FUSE 零宽拦截** —— 拒绝名字含 `Default_Ignorable_Code_Point` 的查找
- **ZRAM LZ4KD** —— LZ4KD 算法、zram 后端入口、锁定默认压缩算法
- **网络增强** —— BBRv3、IPSet 上限 65534、FQ / FQ_CODEL / CAKE、WireGuard、CIFS
- **SUSFS** —— 内核侧来自 `simonpunk/susfs4ksu`
- **ReKernel-X** —— 构建时克隆驱动源码

## 分支

| 分支 | ROOT 方案 | Hook 后端 |
| :-- | :-- | :-- |
| `KernelSU-Branch` | BakaSU 或 FinaSU | 开 SUSFS 为 SUSFS Inline，关闭为 Tracepoint |
| `FolkPatch-Build` | KernelPatch / APatch | 由 `kptools` 打入镜像 |

## 构建

Actions → **Build Kernel · KernelSU** → *Run workflow*

| 输入项 | 取值 |
| :-- | :-- |
| Root manager | `BakaSU`、`FinaSU` |
| SUSFS | 开 / 关 |
| ZRAM LZ4KD 压缩 | 开 / 关 |
| 网络增强 | 开 / 关 |
| FUSE 零宽拦截 | 开 / 关 |
| ReKernel 分支 | `main`、`dev`、`upstream/main`、`upstream/v9.2` |

产物为 `Fuxi-<管理器>-<日期>.zip`，Release 名为 `<管理器>-Build-<日期>-<run>`。

FinaSU 构建会把管理器签名证书注入第二个信任槽，并声明为正式发布密钥（`KSU_SECOND_SIGNATURE_RELEASE=1`），同时必须开启 preinit。

## 刷入

在 Recovery 或 ROOT 管理器中刷入 AnyKernel3 压缩包后重启。内核版本显示为 `5.15.185-AOSPA-BY@Samrtin`。

## 验证

```sh
uname -a
cat /sys/block/zram0/comp_algorithm
cat /proc/sys/net/ipv4/tcp_available_congestion_control
dmesg | grep -E "dispatcher installed|susfs is initialized"
```

## 故障排查

| 现象 | 处理 |
| :-- | :-- |
| 刷完没有 ROOT | 用匹配的 ROOT 方案重新编译，或安装对应版本的管理器 |
| Zygisk Next 报 `Could not connect to service!` | 删除 `/data/adb` 下的 `ap`、`apd`、`fp` 后重启 |
| zram 回退到 `lz4` | `echo 0 > /sys/module/zram/parameters/force_default_comp` |
| 管理器提示 PR 构建 | 带 `KSU_SECOND_SIGNATURE_RELEASE=1` 重新编译 |

## 致谢

- [KernelSU](https://github.com/tiann/KernelSU)
- [BakaSU](https://github.com/Baka-SU/BakaSU)
- [FinaSU](https://github.com/LyraVoid/FinaSU)
- [susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
- [ReKernel-X](https://github.com/myflavor/ReKernel-X)
- [AnyKernel3](https://github.com/osm0sis/AnyKernel3)
- [Neutron-Toolchains](https://github.com/Neutron-Toolchains)
- [WildKernels](https://github.com/WildKernels/kernel_patches)

<div align="center"><sub>与小米、AOSPA 官方无隶属关系。</sub></div>
