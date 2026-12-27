nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
D=$(findmnt -no SOURCE /home || findmnt -no SOURCE /); echo "home on $D"
for b in /sys/block/sd*; do echo "$(basename $b) rot $(cat $b/queue/rotational) sched $(cat $b/queue/scheduler)"; done
snap() { for p in $(ls /proc | grep '^[0-9]*$'); do [ -r /proc/$p/io ] && echo "$p $(awk '/^read_bytes/{r=$2}/^write_bytes/{w=$2}END{print r,w}' /proc/$p/io 2>/dev/null)"; done 2>/dev/null; }
snap > /tmp/cl829_s1_$$; iostat -dxm 20 2 | awk '/^Device/{n++} n==2 && /^(sd|nvme|dm)/{print}' | cut -c1-230; snap > /tmp/cl829_s2_$$
awk 'NR==FNR{r[$1]=$2;w[$1]=$3;next} ($1 in r){d=($2-r[$1])/20e6; e=($3-w[$1])/20e6; if(d>0.2||e>0.2) printf "%s read %.1f write %.1f MB/s\n",$1,d,e}' /tmp/cl829_s1_$$ /tmp/cl829_s2_$$ | sort -k3 -nr | head -20 | while read p rest; do echo "$p $rest $(tr '\0' ' ' < /proc/$p/cmdline | cut -c60-200)"; done
ls -l $HOME/cl829_mtr_scoring/rehearsal_s06/r3_full/packing | cut -c20-120
tail -n 5 /home/thsxw/cl829_mtr_scoring/site_20261225/chain/chain.log | cut -c1-160
echo C18_END
