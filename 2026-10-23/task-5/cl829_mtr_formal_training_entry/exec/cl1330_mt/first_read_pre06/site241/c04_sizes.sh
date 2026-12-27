nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date "+%F %T"
du -s -B1 /mnt/evo/thsxw/cl1346_pre06_a01 /mnt/evo/thsxw/cl1346_pre06_b01
ls -l /mnt/evo/thsxw/cl1346_pre06_a01
pgrep -af cl1346 | grep -v pgrep | cut -c1-160
df -h /mnt/evo /home | cat
