nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_a01
date "+%F %T"; tail -n 22 console.txt | cut -c1-240
d() { awk '$3=="sdb"{print $6*512, $4, $13}' /proc/diskstats; }
r() { awk '/^read_bytes/{print $2}' /proc/$1/io; }
p=$(pgrep -u "$(id -u)" -f "rehearsal/cut53.py RELEASE_LABEL_FREE.json" | tail -n 1)
if [ -n "$p" ]; then
  set -- $(d) $(r $p); sleep 15; set -- "$@" $(d) $(r $p)
  echo "disk sdb: $((($5-$1)/15000000)) MB/s in $((($6-$2)/15)) reads/s, busy $((($7-$3)/150)) %; mine $((($8-$4)/15000000)) MB/s, $(($8/1000000)) MB so far, $(ionice -p $p)"
  ls -l /proc/$p/fd | grep -o "/home.*" | head -2 | cut -c1-140
fi
uptime
