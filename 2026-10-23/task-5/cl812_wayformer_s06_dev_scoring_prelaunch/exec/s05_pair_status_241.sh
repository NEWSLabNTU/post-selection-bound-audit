nvidia-smi
set -eu
root=/home/thsxw/cl812_s06_rehearsal_01
date -Ins
if test -f "$root/paired_01_console.log"; then tail -n 8 "$root/paired_01_console.log"; fi
if test -d "$root/paired_run_01"; then
    find "$root/paired_run_01" -maxdepth 1 -type f -printf '%T@ %f\n' | sort -rn | head -8
fi
