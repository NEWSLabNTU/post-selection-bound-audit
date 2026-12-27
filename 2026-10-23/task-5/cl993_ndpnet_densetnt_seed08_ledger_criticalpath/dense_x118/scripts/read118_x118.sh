nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-06 read on 118 (read-only): job log, window count of the run, the 08 training's latest epoch line.
J=/home/thsxw/dense_x118_20261211
echo "NOW $(date -Is)"
grep -v '^|\|^+\|^ *$' "$J/job.log" | grep -v '^ *[0-9]* thsxw\|^ *[0-9]* root\|^ *[0-9]* aeon\|^ *[0-9]* gdm' | tail -25
echo "WINDOWS_DONE $(grep -c window_setup "$J/run/timing.jsonl" 2>/dev/null)"
ls "$J" | tr '\n' ' '; echo
echo "EPOCH08_NOW $(grep '"epoch"' /home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008.log | tail -1 | cut -c1-90)"
ps -o pid,etime,pcpu,cmd -p 404596,704281 | cut -c1-120
echo "END $(date -Is)"
