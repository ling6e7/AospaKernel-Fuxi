### AnyKernel3 Ramdisk Mod Script
## osm0sis @ xda-developers

### AnyKernel setup
# begin properties
properties() {'kernel.string=AOSPA-Fuxi · 5.15.185 · by Samrtin
do.devicecheck=0
do.modules=0
do.systemless=0
do.cleanup=1
do.cleanuponabort=0
'} # end properties

### AnyKernel install

## boot shell variables
block=boot
is_slot_device=auto
ramdisk_compression=auto
patch_vbmeta_flag=auto

# import functions/variables and setup patching - see for reference (DO NOT REMOVE)
. tools/ak3-core.sh

# build-time info written into the zip by CI
[ -f kernel-info ] && . ./kernel-info
[ -z "$build" ] && build="unknown"
[ -z "$root" ] && root="unknown"
[ -z "$hook" ] && hook="unknown"
[ -z "$susfs" ] && susfs="none"
[ -z "$rekernel" ] && rekernel="unknown"
[ -z "$features" ] && features=""

cur=$(awk '{print $3}' /proc/version 2>/dev/null)
dev=$(getprop ro.product.device 2>/dev/null)
[ -z "$dev" ] && dev="fuxi"

BAR="========================================"

ui_print ""
ui_print "$BAR"
ui_print "  AOSPA . Fuxi Kernel"
ui_print "  $cur"
ui_print "$BAR"
ui_print ""
ui_print "  build     $build"
ui_print "  device    $dev"
ui_print "  slot      ${slot:-unknown}"
ui_print "  current   $cur"
ui_print ""
ui_print "  root      $root"
ui_print "  hook      $hook"
ui_print "  susfs     $susfs"
ui_print "  rekernel  $rekernel"
ui_print ""
[ -n "$features" ] && ui_print "  features  $features" && ui_print ""

kernel_version=$(cat /proc/version | awk -F '-' '{print $1}' | awk '{print $3}')
case "$kernel_version" in
5.1*) ksu_supported=true ;;
6.1*) ksu_supported=true ;;
*) ksu_supported=false ;;
esac

ui_print "  -> ksu_supported: $ksu_supported"

if [ ! $ksu_supported ]; then
    ui_print " " "  -> Non-GKI device, abort." "  This kernel targets Linux 5.15 GKI."
    exit 1
fi

# boot install
if [ -L "/dev/block/bootdevice/by-name/init_boot_a" ]; then
    split_boot # for devices with init_boot ramdisk

    flash_boot # for devices with init_boot ramdisk
else
    dump_boot # use split_boot to skip ramdisk unpack, e.g. for devices with init_boot ramdisk

    write_boot # use flash_boot to skip ramdisk repack, e.g. for devices with init_boot ramdisk
fi

ui_print ""
ui_print "$BAR"
ui_print "  done - reboot to apply"
ui_print "$BAR"
ui_print ""
## end boot install
