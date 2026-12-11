# CL447 read-only: write-rate probe of the running product (two size readings 120 s apart)
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
sleep 420
f=$(ls -t $S/h5/*/0.h5 | head -1); echo $f
a=$(stat -c %s $f); ta=$(date +%s); sleep 120; b=$(stat -c %s $f); tb=$(date +%s)
echo "size $a -> $b in $((tb-ta)) s; bytes/s $(( (b-a)/(tb-ta) ))"
date -Iseconds; uptime; grep MemAvailable /proc/meminfo
tail -4 $(ls -t $S/runtime/driver-batch-*.stdout.log | head -1) | cut -c1-400
