# Research 11, read-only. Who holds GPU0 on 241 after K6 a02 closed and the MTR 06 run log
# printed C_VERIFIED. Lists the compute apps of GPU0 with owner, age and command name, the
# last lines of the MTR 06 run log that carry a stage word, and the memory line.
# Opens no study file, writes nothing, signals nothing.
set -u
date -Is
nvidia-smi -i 0 --query-gpu=uuid,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo '== compute apps on GPU0'
nvidia-smi -i 0 --query-compute-apps=pid,used_memory,process_name --format=csv,noheader
for p in $(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader); do
  ps -o user=,pid=,ppid=,lstart=,etimes=,stat=,args= -p "$p" | cut -c1-260
  ps -o user=,pid=,args= -p "$(ps -o ppid= -p "$p" | tr -d ' ')" | cut -c1-200
done
echo '== MTR 06 run log, stage lines'
grep -E '^(FIRST_NEW |C_END|C_VERIFIED|STOP |INTERRUPTED|F_|EXIT|DONE|RELEASE|END)' /home/thsxw/cl1286_mtr06_gpu0/run.log | tail -8 | cut -c1-200
tail -n 3 /home/thsxw/cl1286_mtr06_gpu0/run.log | cut -c1-200
echo '== tmux sockets of this account'
ls /tmp/tmux-"$(id -u)"/ 2>&1 | head -20
grep -E 'MemTotal|MemAvailable' /proc/meminfo
date -Is
