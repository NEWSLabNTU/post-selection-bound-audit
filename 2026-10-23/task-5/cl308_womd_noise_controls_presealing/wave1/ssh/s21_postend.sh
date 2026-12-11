nvidia-smi
# CL308 resume-2 section 1 (read-only): training-end record, own-task states, one admission probe.
R=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
T=/home/thsxw/cl131/cl308_womd_noise_w1
date -Ins; cat /proc/loadavg
echo "=== training end"
ps -p 588710 -o pid,args --no-headers || echo "PID 588710 not present"
ls -la --time-style=full-iso "$R/job/"; echo "--- terminal.json"; cat "$R/job/terminal.json"; echo
ls -la --time-style=full-iso "$R/runtime/womd-s20261008-v2/checkpoints" | tail -n 8
echo "checkpoint_complete $(grep -c '"kind":"checkpoint_complete"' "$R/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl")"
tail -n 1 "$R/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl" | cut -c1-600
ps -o pid,user,etimes,args -u thsxw --no-headers | grep -E "train_entry|job_formal" | grep -v grep | cut -c1-160
echo "=== own tasks"
ps -o pid,ni,etimes,pcpu,args -u thsxw --no-headers | grep -E "cl3[0-9][0-9]|cl2[0-9][0-9]|formal_s2026|bwrap|systemd-run" | grep -v grep | cut -c1-200
for d in cl307_womd_recompute cl286_noise_controls_data cl286_noise_controls_execution cl268_trbias formal_s20261008; do
  echo "--- $d latest: $(find /home/thsxw/cl131/$d -maxdepth 3 -printf '%TY-%Tm-%Td %TT %p\n' 2>/dev/null | sort | tail -n 1)"; done
ls -la --time-style=full-iso /home/thsxw/cl131/ | tail -n 8
echo "=== cl308"
ls "$T/work/status"; cat "$T/work/status/YIELD"; du -sb "$T/work/ktest"
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep || echo "no cl308 process"
echo "=== admission probe"
python3 "$T/code/admission.py" entry probe_w1r2 cpu 20000000000; echo "admission rc $?"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
df -B1 /home | tail -1
date -Ins
echo === end
