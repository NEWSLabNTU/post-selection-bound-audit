# CL447 read 1 (read-only): list AutoBot H5 build code dirs on 243 (names, sizes). Dev-named entries are listed by name only.
P=/mnt/disk1/thsxw/unitraj_av2_v1
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
date -Iseconds; df -B1 /mnt/disk1 | tail -1; free -b | head -2
for d in "$P"/code/task_CL83_h5_serial_v4_1 "$P"/code/task_CL75_h5_serial_v4 "$P"/code/task_CL65_h5_batch0006_r2 "$P"/code/task_CL62_h5_batch0006 "$P"/code/task_CL72_h5_serial; do
  echo "=== $d"; find "$d" -maxdepth 3 -printf '%y %s %TY-%Tm-%Td %p\n' 2>&1 | sort -k4 | head -80
done
echo "=== code dir names"; ls "$P/code"
echo "=== runtime dir names"; ls "$P/runtime"
