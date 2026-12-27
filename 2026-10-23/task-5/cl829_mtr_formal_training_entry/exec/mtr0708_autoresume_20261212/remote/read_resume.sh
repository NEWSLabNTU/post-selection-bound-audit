nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: state of the two auto-resume watchers
R=/tmp3/thsxw_mtr_formal
date -Is
pgrep -af auto_resume_142.py
for s in 08 07; do
  echo "== $s"
  ls -la $R/mtr0708_resume/state_$s 2>/dev/null | tail -n +4
  tail -n 4 $R/mtr0708_resume/state_$s/watch.log 2>/dev/null | cut -c1-900
  cat $R/mtr0708_resume/state_$s/WATCH_DONE.json 2>/dev/null; echo
  cut -c1-700 $R/control/cl829-mtr-nuplan-s202610$s/RESUME_RECORD.jsonl 2>/dev/null
done
