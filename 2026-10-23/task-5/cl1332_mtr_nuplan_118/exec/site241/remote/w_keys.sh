nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
grep -E "^KEYS_TEST|^Traceback|Error" C:/Program Files/Git/home/thsxw/cl829_mtr_scoring/site_20261225/keys/keys.log | tail -n 3 | cut -c1-300
tail -n 1 C:/Program Files/Git/home/thsxw/cl829_mtr_scoring/site_20261225/keys/keys.log | cut -c1-200
echo W_END
