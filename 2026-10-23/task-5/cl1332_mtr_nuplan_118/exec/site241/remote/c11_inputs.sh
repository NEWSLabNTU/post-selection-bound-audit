nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl829_mtr_dev_input_20261212/all_01
head -c 1500 $D/WINDOWS.jsonl; echo
w=$(head -1 $D/WINDOWS.jsonl | grep -o '"window_id": *"[0-9a-f]*"' | grep -o '[0-9a-f]\{64\}')
head -c 1800 $D/windows/$w/INPUT.json; echo
head -c 400 /home/thsxw/cl788/full01_20261130_s05/full/cache/WINDOWS.jsonl; echo
head -3 /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv
echo C11_END
