nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-06 on 118: start x118_job.sh detached (setsid nohup); refuses if the job log exists or REF_OK is absent.
set -eu
J=/home/thsxw/dense_x118_20261211
echo "START $(date -Is)"
test -e "$J/ref/REF_OK" || { echo "REFUSED: no REF_OK"; exit 1; }
test ! -e "$J/job.log" || { echo "REFUSED: job.log exists"; exit 1; }
sha256sum "$J/code/x118_job.sh"
setsid nohup bash "$J/code/x118_job.sh" > "$J/job.log" 2>&1 < /dev/null &
echo "JOB_PID $!"
sleep 20
cat "$J/job.log" | head -40
ps -o pid,ppid,etime,cmd -u thsxw | grep -v grep | grep "dense_x118" || true
echo "END $(date -Is)"
