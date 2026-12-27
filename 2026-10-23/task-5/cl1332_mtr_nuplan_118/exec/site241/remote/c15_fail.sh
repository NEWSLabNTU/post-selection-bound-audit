nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
echo "== keys"; cut -c1-600 $W/keys/keys.log
echo "== chain"; tail -n 30 $W/chain/chain.log | cut -c1-900
echo "== disp"; tail -n 3 $W/disp/disp_s06.log $W/disp/run.log | cut -c1-300
echo C15_END
