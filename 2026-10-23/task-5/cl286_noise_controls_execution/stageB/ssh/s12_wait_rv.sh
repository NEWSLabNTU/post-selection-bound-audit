# CL286 stage B wait: block up to 100 min until stage.rc matches rv_rc|stopped|end=, then print status (read-only).
W=/home/thsxw/cl131/cl286_noise_controls_execution; DD=/home/thsxw/cl131/cl286_noise_controls_data; G=$W/stageB/gates
i=0; while [ $i -lt 300 ]; do grep -qE 'rv_rc|stopped|end=' $G/stage.rc && break; sleep 20; i=$((i+1)); done
date -Iseconds; uptime; cat $G/stage.rc
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
tail -n 2 $W/stageB/logs/k.log 2>/dev/null | cut -c1-300
for f in $W/stageB/logs/r_*.log $W/stageB/logs/v_*.log $W/stageB/logs/rv.log; do test -f $f && { echo "== $f"; grep -v Warning $f | grep -v append | tail -n 2 | cut -c1-400; }; done
ls $W/stageB/runs/ 2>/dev/null | tr '\n' ' '; echo
for d in $DD/N1/*/* $DD/N1b/*/* $DD/N2/*/*/ledger; do test -d $d && echo "$d $(ls $d/w 2>/dev/null | wc -l)"; done 2>/dev/null
du -sB1 $DD 2>/dev/null; df -B1 /home | tail -1
ps -eo pid,ni,pcpu,etime,args | grep -E "cl286_g|run_stageB" | grep -v grep | cut -c1-140
echo === end
