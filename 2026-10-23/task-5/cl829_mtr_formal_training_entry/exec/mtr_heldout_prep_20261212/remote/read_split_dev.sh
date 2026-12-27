nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
cd /home/thsxw/cl829_mtr_input_split_r1
tail -2 dev_all_stdout.txt; tail -c 600 dev_all_stderr.txt; wc -l dev_all/WINDOWS.jsonl; ls -la dev_all | head -8
