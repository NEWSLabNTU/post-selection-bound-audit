# CL307 bounded wait (<= 45 min): returns when the formal v7 supervisor log shows the given marker or finish. Read-only.
W=/home/thsxw/cl131/cl307_womd_recompute/work_v7; L=$W/artifacts/STAND-IN_supervisor.log
for i in $(seq 1 90); do
  if grep -q "finish:\|resources\|verdict event\|spawned fixtures" $L 2>/dev/null; then break; fi
  sleep 30
done
date -Ins; cat /proc/loadavg
grep -v "pass 2" $L | tail -n 20 | cut -c1-300
echo ===; tail -n 12 $W/artifacts/STAND-IN_adjudicator.log 2>/dev/null | cut -c1-250
ls --full-time /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints | tail -2
