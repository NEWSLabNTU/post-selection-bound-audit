nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
grep -E "^CHAIN_END|^Traceback|FAIL " C:/Program Files/Git/home/thsxw/cl829_mtr_scoring/site_20261225/chain/chain.log | tail -n 3 | cut -c1-300
tail -n 1 C:/Program Files/Git/home/thsxw/cl829_mtr_scoring/site_20261225/chain/chain.log | cut -c1-200
echo W_END
