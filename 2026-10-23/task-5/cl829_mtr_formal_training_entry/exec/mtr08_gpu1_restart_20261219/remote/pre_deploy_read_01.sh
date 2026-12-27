nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only, before the deployment: free space, new places, and whether the pipe form used in deploy_02.sh works in this kind of session.
date -Is
R=/tmp3/thsxw_mtr_formal
df -BG --output=target,size,avail /tmp3 /home/thsxw/labdrive_home
for d in $R/mtr08_gpu1_20261219 $R/control/cl829-mtr-nuplan-s20261008-gpu1 $R/runs/cl829-mtr-nuplan-s20261008-a0002 $R/tmp-n08-a2 /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002; do if test -e $d; then echo "PRESENT $d"; else echo "FREE $d"; fi; done
ls -l /proc/self/fd | cut -c1-140
( set -euo pipefail; echo '{"paths_equal_config": true}' | tee /dev/stderr | grep -q '"paths_equal_config": true'; echo PIPE_FORM_OK )
echo "pipe form rc $?"
( set -euo pipefail; echo '{"paths_equal_config": false}' | tee /dev/stderr | grep -q '"paths_equal_config": true'; echo PIPE_FORM_WRONG )
echo "pipe form rc on a false value $?"
tail -n 1 $R/runs/cl829-mtr-nuplan-s20261007-a0001/runs/*/step_log_rank0.jsonl | cut -c1-100
cat /sys/block/sdc/queue/scheduler 2>/dev/null
echo PRE_DEPLOY_READ_DONE
