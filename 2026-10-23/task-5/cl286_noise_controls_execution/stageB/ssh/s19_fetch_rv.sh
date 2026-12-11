# CL286 s19: read-only. Print sizes then a base64 tar of the R/V gate records, R investigation and their logs.
W=/home/thsxw/cl131/cl286_noise_controls_execution; G=$W/stageB/gates
date -Ins
cd $W/stageB || exit 3
ls -l gates logs rinv | cut -c1-200
echo === tar
tar czf - gates/GATE_R*.json gates/GATE_V*.json gates/V_*.jsonl gates/R_INVESTIGATION.json gates/R_INV_WINDOWS_*.jsonl gates/stage.rc rinv/rinv.rc logs/rinv.log logs/rinv_gpu_at_start.txt logs/r_*.log logs/v_*.log logs/rv.log logs/k.log 2>/dev/null | base64 -w 0
echo
echo === endtar
date -Ins
