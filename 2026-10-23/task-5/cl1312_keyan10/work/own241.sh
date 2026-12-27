set -eu
pid=1002362
test "$(stat -c %u /proc/$pid)" = "$(id -u)"
for i in 1 2; do
date -Is
ps -p "$pid" -o pid,ppid,lstart,etime,time,pcpu,rss,nlwp,stat,wchan:18
awk '{print "ticks", $14, $15, "birth", $22, "io_wait_ticks", $42}' /proc/$pid/stat
grep -E '^(read_bytes|write_bytes|rchar|wchar):' /proc/$pid/io
if [ "$i" = 1 ]; then nvidia-smi pmon -i 0 -s um -c 4 |awk -v p="$pid" '/^#/ || $2==p'; fi
done
cd /home/thsxw/cl1286_mtr06_gpu0
for d in commits certificate/w diagnostics; do echo "$d $(ls -1 "$d"|wc -l)"; done
date -Is
