# read-only: wait until my input gates have ended (looks every 60 s through /proc), then show their receipts and the console
nvidia-smi -i 1 --query-gpu=memory.used,utilization.gpu --format=csv,noheader
P=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
while grep -q input_gates_241.sh /proc/4091957/cmdline 2>/dev/null; do sleep 60; done
sleep 2
date '+%F %T %z'
cat $P/input_gates_console.txt
echo ==FILES; ls -l $P/sets/input_gates; cat $P/sets/input_gates/FAILED.json 2>/dev/null
cat $P/sets/input_gates/SEAL.json
sha256sum $P/sets/input_gates/* $P/input_gates_console.txt
