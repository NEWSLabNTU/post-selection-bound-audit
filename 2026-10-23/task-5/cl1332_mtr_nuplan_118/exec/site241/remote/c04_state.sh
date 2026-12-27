nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
grep COPIED $W/copy.log; tail -n 1 $W/copy.log
cat $W/index_all.log
grep -v "^PASS" $W/small_s06_b.log | cut -c1-300; grep -c "^PASS" $W/small_s06_b.log
awk '{print "LOAD", $1, $2}' /proc/loadavg; df -BG --output=avail /home | tail -1
echo C04_END
