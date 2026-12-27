nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_dev_input_20261212
date -Is; tail -n 3 all_01_stdout.txt; wc -l all_01/WINDOWS.jsonl; du -sb all_01
if [ -e all_01/RESULT.json ]; then sha256sum all_01/RESULT.json all_01/WINDOWS.jsonl; echo BEGIN_FILES; for f in all_01/RESULT.json all_01/WINDOWS.jsonl; do echo "FILE $f $(sha256sum < $f | cut -c1-64)"; xz -c $f | base64 -w 0; echo; done; echo ALL_DONE; fi
