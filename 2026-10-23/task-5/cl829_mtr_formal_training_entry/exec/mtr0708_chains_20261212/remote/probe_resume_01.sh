nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
# read only: what a finished formal nuPlan run leaves behind (06 a0001, a0002), and the NAS replicas
R=/tmp3/thsxw_mtr_formal
date -Is
python3 --version
for a in a0001 a0002; do
  I=cl829-mtr-nuplan-s20261006
  O=$R/runs/$I-$a
  echo "== $a"
  ls -la $O | tail -n +2
  ls $O/runs/*/
  ls $O/checkpoints | head -4; ls $O/checkpoints | wc -l
  ls -la $R/control/$I | tail -n +4 | cut -c30-200
  ls $R/control/$I/runner-$I-$a 2>/dev/null
  cat $R/control/$I/runner-$I-$a/terminal.json $R/control/$I/runner-$I-$a/training.json 2>/dev/null
  echo
  for d in $O/runs/*/; do
    cut -c1-160 $d/run_events.jsonl | awk -F'"kind"' '{print substr($2,1,60)}' | sort | uniq -c
    grep -h '"kind": *"run_failed"' $d/run_events.jsonl | cut -c1-900
    head -c 700 $d/step_log_rank0.jsonl 2>/dev/null | head -1; tail -n 1 $d/step_log_rank0.jsonl 2>/dev/null
    head -c 900 $d/run_end_record.json 2>/dev/null; echo
  done
  head -n 2 $O/RUN_LINEAGE.jsonl | cut -c1-1300
  wc -l $O/RUN_LINEAGE.jsonl
done
ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006 | head -14
ls -d $R/nuplan_short_20261202_a/ref_c $R/nuplan_short_20261202_a/ref_c/*; 
echo PROBE_RESUME_DONE
