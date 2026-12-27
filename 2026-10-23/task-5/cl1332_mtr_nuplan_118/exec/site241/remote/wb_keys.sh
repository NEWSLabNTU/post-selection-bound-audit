nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo W_BEGIN
grep -E "^KEYS_TEST|^Traceback" C:/Program Files/Git/home/thsxw/cl829_mtr_scoring/site_20261225/keys/keys.log | tail -n 3 | cut -c1-300
echo W_MARK
tail -n 1 C:/Program Files/Git/home/thsxw/cl829_mtr_scoring/site_20261225/keys/keys.log | cut -c1-200
echo W_END
