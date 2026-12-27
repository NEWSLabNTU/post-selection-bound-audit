nvidia-smi --query-gpu=index,memory.used --format=csv
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1058_03/run/real
tail -c 2500 $R/waiter_s07_later/console_00_zero_gates.txt
ls $R/sets/s07_zero_gates; cat $R/sets/s07_zero_gates/FAILED.json
cat $R/waiter_s07_later/params_00_zero_gates.json
