nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
cat $W/memtest_small.console.txt
tail -n 1 $W/input_gates_console.txt
grep "CHECK\|RESULT" $W/rehearsal_p7g_04/console.txt | cut -c1-200 | tail -n 4
grep -c " PASS" $W/rehearsal_p7g_04/console.txt; grep " FAIL" $W/rehearsal_p7g_04/console.txt | cut -c1-300
uptime; date '+%F %T %z'
