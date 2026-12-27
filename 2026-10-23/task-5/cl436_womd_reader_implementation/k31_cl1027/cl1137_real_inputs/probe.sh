nvidia-smi
set -eu
date -Is
df -B1 /mnt/evo
grep MemAvailable /proc/meminfo
cat /proc/loadavg
if test -e /mnt/evo/thsxw/cl1137_reader_real_inputs || test -L /mnt/evo/thsxw/cl1137_reader_real_inputs; then echo ROOT_PRESENT; else echo ROOT_UNUSED; fi
ls -d /home/thsxw/cl436_womd_reader/*env* /home/thsxw/cl436_womd_reader/.*env* 2>/dev/null || true
command -v python3
