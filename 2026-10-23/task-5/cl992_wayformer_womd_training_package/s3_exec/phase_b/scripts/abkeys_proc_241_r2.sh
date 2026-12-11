set -u
# r2 of abkeys_proc_241.sh (54358bd4..., which stays as delivered): read-only, by /proc and stat only.  Whether the
# attempt-1 key reader is gone (its ssh client on the PC was closed at 23:07:16), MemAvailable, the device of the
# AutoBot cache and its rotational flag, and the sizes of the 100 AutoBot 0.h5 files (sum, max) for the r2 reader,
# which holds one file in memory at a time.  Writes nothing, signals nothing.
export LC_ALL=C
C=/mnt/evo/thsxw/womd_train/cache_v2
echo "CLOCK $(date '+%F %T %z')"
echo "== attempt-1 readers: $(pgrep -u "$(id -u)" -fc 'env_stage0_py39_plan2/bin/python -I -B - /mnt/evo/thsxw/womd_train/cl992_s3/code')"
for p in $(pgrep -u "$(id -u)" -f 'env_stage0_py39_plan2/bin/python -I -B - /mnt/evo/thsxw/womd_train/cl992_s3/code'); do echo "pid $p $(grep '^State:' /proc/$p/status) etimes=$(ps -o etimes= -p $p)"; done
grep -E '^(MemTotal|MemAvailable|SwapFree):' /proc/meminfo
echo "== device"; df -B1 "$(readlink -f $C)" | tail -n 1; D=$(df --output=source "$(readlink -f $C)" | tail -n 1); echo "source=$D"
B=$(basename "$D" | sed 's/[0-9]*$//; s/p$//'); [ -e /sys/block/$B/queue/rotational ] && echo "rotational($B)=$(cat /sys/block/$B/queue/rotational)"
echo "== sizes"
S=0; M=0; N=0
for s in $(printf '%s\n' 00008 00020 00024 00031 00033 00041 00065 00073 00079 00082 00124 00128 00129 00139 00144 00168 00180 00196 00198 00218 00219 00225 00239 00250 00256 00268 00276 00279 00293 00300 00302 00309 00348 00351 00356 00378 00390 00417 00436 00444 00451 00458 00476 00530 00532 00534 00537 00541 00558 00570 00573 00578 00590 00598 00603 00604 00635 00644 00651 00658 00682 00688 00706 00720 00736 00739 00743 00751 00753 00779 00780 00789 00795 00800 00821 00829 00844 00849 00854 00859 00874 00883 00885 00887 00894 00900 00904 00906 00910 00926 00931 00939 00953 00959 00960 00970 00975 00980 00987 00994); do
  z=$(stat -c %s $C/training-$s/0.h5); S=$((S + z)); N=$((N + 1)); [ "$z" -gt "$M" ] && M=$z
done
echo "files=$N sum_bytes=$S max_bytes=$M"
echo "== load"; cat /proc/loadavg
echo "CLOCK_END $(date '+%F %T %z')"
