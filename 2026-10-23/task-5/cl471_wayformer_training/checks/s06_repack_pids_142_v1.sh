# CL471 supplement 06: read-only; are the two repack_daemon pids one daemon and its job for batch 0013?
nvidia-smi -L > /dev/null
date -Iseconds
for p in $(pgrep -u thsxw -f '[r]epack_daemon.sh'); do
  ps -o pid,ppid,sid,etime,args -p "$p" | cut -c1-170
  echo "children of $p:"
  ps -o pid,ppid,etime,args --ppid "$p" | cut -c1-200
done
echo "0013 log:"
cat /tmp3/thsxw_wf/repack/logs/repack_train-s02-batch-0013-wayformer-full.log | cut -c1-200
