set -u
date "+NOW %F %T"
nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
ls -la /home/thsxw/cl1001_delta_wf_lock_01
if [ -e /home/thsxw/cl1001_delta_wf_lock_01/real_01 ]; then echo "REAL_01_EXISTS"; else echo "REAL_01_ABSENT"; fi
pgrep -u thsxw -af "delta_wf_lock.py" | grep -v pgrep || echo "NO_LOCK_PROCESS"
echo PRECHECK_END
