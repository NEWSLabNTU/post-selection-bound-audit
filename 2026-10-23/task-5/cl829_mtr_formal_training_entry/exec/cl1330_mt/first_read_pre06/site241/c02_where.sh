nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01/run
date "+%F %T"
for t in planted blank; do
  echo "== $t"
  cut -c1-300 $t/root/admin/ACCESS_20261006.jsonl
  cut -c1-300 $t/root/admin/STORE_20261006.jsonl | tail -n 12
  tail -c 600 $t/root/admin/20261006_01.out; tail -c 600 $t/root/admin/20261006_01.err
  tail -n 3 $t/parent_20261006_01.txt | cut -c1-300
  ls -l --time-sort $t/root 2>/dev/null || ls -lt $t/root
done
for p in $(pgrep -f 'cl1346_pre06_b01/code/seed41.py'); do
  echo "pid $p"; ps -o etimes=,times=,rss= -p $p; grep rchar /proc/$p/io; ls -l /proc/$p/fd | grep -o '/home/.*'
done
