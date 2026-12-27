nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
cd /home/thsxw/cl829_mtr_scoring/site_20261225/rebuild_r2
cat rebuild.log | cut -c1-700; wc -l dev_all/WINDOWS.jsonl; tail -c 300 dev_all_stderr.txt; df -BG --output=avail /home | tail -1
echo C48_END
