nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; cut -c1-20 /proc/loadavg
mine() { for p in $(pgrep -u thsxw -f 'cl1341|run41|parent41|seed41|state2|dress42|receive'); do awk -v p=$p '/^read_bytes|^write_bytes/ {print p, $1, $2}' /proc/$p/io 2>/dev/null; done; }
dev() { awk '$3=="sdb" {print $6*512, $10*512}' /proc/diskstats; }
s5() { cat /proc/2099191/stat /proc/2099192/stat /proc/2099193/stat | awk '{print $14+$15}' | tr '\n' ' '; }
mine > /tmp/m1_$$; a=$(dev); s=$(s5); sleep 15; mine > /tmp/m2_$$; b=$(dev); t=$(s5)
awk 'NR==FNR {x[$1" "$2]=$3; next} ($1" "$2) in x {d[$2]+=$3-x[$1" "$2]} END {for (k in d) printf "mine %s %.1f MB/s; ", k, d[k]/15e6; print ""}' /tmp/m1_$$ /tmp/m2_$$
echo "$a $b" | awk '{printf "sdb in all: read %.1f write %.1f MB/s\n", ($3-$1)/15e6, ($4-$2)/15e6}'
echo "S5 ticks $s -> $t (1500 = full)"
iostat -x -d sdb nvme1n1 3 2 | awk '/Device/{n++} n==2 {print $1, "r/s", $2, "r_await", $6, "w/s", $8, "w_await", $12, "util", $NF}' | grep -v Device
tail -n 12 /home/thsxw/cl1341_first_read_b05/probe/console.txt | cut -c1-110; ls /home/thsxw/cl1341_first_read_b05/probe
tail -n 1 /home/thsxw/cl1341_transfer_code/govern_r3.log; tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r4.log
