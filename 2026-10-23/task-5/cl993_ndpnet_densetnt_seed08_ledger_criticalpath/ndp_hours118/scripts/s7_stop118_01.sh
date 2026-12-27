nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Stop the S7 waiter on 118 (supplement CL1017 section 1, kept by CL1017-02). Stops only processes of user thsxw whose
# session id is the waiter's (setsid at launch: session 782963), after checking the waiter's command line. Does not touch
# NDPNet 08 training (3603293) or DenseTNT 08 training (704281). Writes nothing under the job folder.
J=/home/thsxw/ndp_hours118_20261211
W=782963
echo "NOW $(date -Is)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
echo "--- 08 supervisor tail"; tail -2 /home/thsxw/ndpnet_womd_prep_20261202/formal_08/supervisor.log | cut -c1-300
echo "--- job.log (whole)"; cat "$J/job.log" | cut -c1-300
echo "--- job dir"; ls -la "$J"
echo "--- processes in session $W (before)"
ps -eo pid,ppid,pgid,sid,user,etime,args | awk -v s=$W 'NR==1 || $4==s' | cut -c1-220
cmd=$(tr '\0' ' ' < /proc/$W/cmdline 2>/dev/null)
echo "WAITER_CMDLINE $cmd"
case "$cmd" in
  *"$J/code/s7_job.sh"*) ;;
  *) echo "REFUSED: pid $W is not the S7 waiter (or is gone); nothing signalled"; exit 1 ;;
esac
pids=$(ps -eo pid,sid,user | awk -v s=$W '$2==s && $3=="thsxw" {print $1}')
echo "SIGNAL_TERM $pids"
kill -TERM $pids
sleep 5
left=$(ps -eo pid,sid | awk -v s=$W '$2==s {print $1}')
if [ -n "$left" ]; then echo "STILL_PRESENT after TERM: $left"; ps -o pid,args -p $left | cut -c1-200; fi
echo "--- processes in session $W (after)"
ps -eo pid,ppid,pgid,sid,user,etime,args | awk -v s=$W 'NR==1 || $4==s' | cut -c1-220
echo "--- training processes still present"
ps -o pid,etime,args -p 3603293,704281 | cut -c1-160
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
echo "END $(date -Is)"
