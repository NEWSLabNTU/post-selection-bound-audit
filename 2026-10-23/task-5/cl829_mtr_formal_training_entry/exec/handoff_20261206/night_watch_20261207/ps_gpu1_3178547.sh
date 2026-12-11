set -u
# Read-only (2026-12-07 21:4x, user request "只读查清是谁的进程（ps 看属主和命令行）"): owner and command line of the
# compute processes on GPU1 and of their parents. Prints only; sends no signal; writes nothing.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
echo CL829_PS_TARGET
ps -o user:20,pid,ppid,lstart,etime,pcpu,rss,args -p 3178547 || echo "pid 3178547 not present"
echo CL829_PS_PARENT
P=$(ps -o ppid= -p 3178547 | tr -d ' ')
if [ -n "$P" ]; then ps -o user:20,pid,ppid,lstart,etime,args -p "$P"; fi
echo CL829_PS_OURS
ps -o user:20,pid,ppid,lstart,etime,args -p 3177161,322219 || true
echo CL829_PS_GPU1_ALL
for q in $(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader,nounits | awk -F', ' '$1=="GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"{print $2}'); do
  ps -o user:20,pid,ppid,lstart,etime,args -p "$q" | tail -n +2
done
echo CL829_PS_END
