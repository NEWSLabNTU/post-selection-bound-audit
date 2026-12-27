nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
snap() { for p in $(pgrep -u thsxw -f "python"); do r=$(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null); [ -n "$r" ] && echo "$p $r"; done; }
snap > $HOME/cl829_mtr_scoring/site_20261225/s1.txt
iostat -dxm 25 2 | awk '/^sdb/{n++} n==2 && /^sdb/{print "sdb read MB/s", $3, "write", $9, "wait ms", $6, "queue", $(NF-1), "util", $NF}'
snap > $HOME/cl829_mtr_scoring/site_20261225/s2.txt
cd $HOME/cl829_mtr_scoring/site_20261225
awk 'NR==FNR{r[$1]=$2;next} ($1 in r) && $2-r[$1]>5000000 {print $1, ($2-r[$1])/25e6}' s1.txt s2.txt | sort -k2 -nr | head -20 | while read p v; do echo "$v MB/s pid $p $(ionice -p $p) $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-150 | sed 's/.*envs.unitraj_cu128.bin.//')"; done
tail -n 2 full_s06.log | cut -c1-200; tail -n 2 full_s07.log | cut -c1-200
echo C34_END
