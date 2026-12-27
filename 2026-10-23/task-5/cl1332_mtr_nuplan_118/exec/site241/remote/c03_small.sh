nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
tail -n 2 $W/copy.log
cut -c1-230 $W/small_s06_b.log
df -h /home | tail -1
echo C03_END
