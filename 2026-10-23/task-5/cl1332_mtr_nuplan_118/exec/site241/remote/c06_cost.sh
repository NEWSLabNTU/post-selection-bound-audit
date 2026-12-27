nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring
tail -n 9 $W/site_20261225/small_s06_b.log | cut -c1-200
R=$W/rehearsal_s06/r3_small
ls -la --time-sort $R 2>/dev/null | head -3
ls -l --time-style=full-iso $R/normal.primary $R/normal.primary/formal $R/normal.primary/certificate | awk '{print $5,$7,$9}'
ps -u thsxw -o pid,psr,pcpu,rss,etime,args --sort=-pcpu | grep -v "ps -u" | cut -c1-170 | head -24
cat $W/site_20261225/index_all.log | tail -2
echo C06_END
