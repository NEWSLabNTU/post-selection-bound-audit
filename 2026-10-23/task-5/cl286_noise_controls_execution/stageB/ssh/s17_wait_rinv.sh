# CL286 s17: wait (read-only, up to 5 h) until the R investigation runner records an end state, then print status.
W=/home/thsxw/cl131/cl286_noise_controls_execution; G=$W/stageB/gates; RC=$W/stageB/rinv/rinv.rc
i=0; while [ $i -lt 890 ]; do grep -qE 'rinv_rc|not_run|stopped' $RC && break; sleep 20; i=$((i+1)); done
date -Ins; cat $RC; cat $G/stage.rc
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
grep -v Warning $W/stageB/logs/rinv.log 2>/dev/null | grep -v append | tail -n 12 | cut -c1-600
for f in $G/GATE_R_*.json $G/GATE_V_*.json $G/GATE_R.json $G/GATE_V.json $G/R_INVESTIGATION.json $G/R_INV_WINDOWS_*.jsonl; do test -f $f && sha256sum $f; done
ps -eo pid,etime,args | grep -E "run_stageB|rinv_run|cl286_" | grep -v grep | cut -c1-140
df -B1 /home | tail -1
echo === end
