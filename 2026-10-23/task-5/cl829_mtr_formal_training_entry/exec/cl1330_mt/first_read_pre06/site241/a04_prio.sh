nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_a01
date "+%F %T"; tail -n 12 console.txt | cut -c1-220
# only the reading process of my own trial, known by its full command line: ordinary disk priority instead of idle (ruling of the coordinator)
for p in $(pgrep -u "$(id -u)" -f "rehearsal/cut53.py RELEASE_LABEL_FREE.json 20261006 /mnt/evo/thsxw/cl1346_pre06_a01/KEPT_06.npz"); do
  c=$(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-120)
  echo "pid $p | $c | before: $(ionice -p $p)"
  case "$c" in */python*) ionice -c 2 -n 4 -p $p; echo "pid $p after: $(ionice -p $p)";; esac
  a=$(awk '/^rchar/{print $2}' /proc/$p/io); b=$(awk '/^read_bytes/{print $2}' /proc/$p/io); sleep 20
  a2=$(awk '/^rchar/{print $2}' /proc/$p/io); b2=$(awk '/^read_bytes/{print $2}' /proc/$p/io)
  echo "read so far $((a2/1000000)) MB, from disk $((b2/1000000)) MB | now $(((a2-a)/20000000)) MB/s, from disk $(((b2-b)/20000000)) MB/s"
done
cat /sys/block/sdb/queue/scheduler; uptime; cat pace
