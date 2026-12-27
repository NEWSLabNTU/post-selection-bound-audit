nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only: where a small CPU rehearsal can run without disturbing the trainings.
date -Is
uptime; nproc; free -g | head -2
df -hT / /tmp /tmp3 /home 2>/dev/null
/usr/bin/python3 -V; which fincore nice ionice
ls -ld /tmp3/thsxw_cl1103_rehearsal_20261213 /tmp/thsxw_cl1103_rehearsal_20261213 2>&1
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-300
ls -d /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry /tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1/entry_resume
date -Is
echo PROBE_DONE
