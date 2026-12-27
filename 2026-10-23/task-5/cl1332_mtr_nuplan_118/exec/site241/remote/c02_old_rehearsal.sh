nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring
tail -n 1 $W/site_20261225/copy.log
ls $W $W/site_20261225; for f in $(ls $W/*.sh $W/*/*.sh 2>/dev/null | head -12); do echo "== $f"; grep -v "^[A-Za-z0-9+/=]\{70,\}$" $f | cut -c1-600 | tail -25; done
echo OLD_END
