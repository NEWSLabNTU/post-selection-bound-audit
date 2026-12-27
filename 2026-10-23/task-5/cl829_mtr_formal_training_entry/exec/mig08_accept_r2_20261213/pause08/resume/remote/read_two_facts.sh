nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only, small files: CL1110 section 3 item 5 - the old watcher of seed 08, and what the armed seed-07 chain and watcher did.
R=/tmp3/thsxw_mtr_formal
date -Is
echo "== terminal record of seed 08"; cat $R/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001/terminal.json 2>/dev/null || echo not_ended; echo
echo "== processes"; pgrep -af "auto_resume_142.py|chain_mtr.py|resume_after_stop|cl829-mtr-nuplan" | cut -c1-260
echo "== old watcher of 08: last lines, its end record"
tail -n 4 $R/mtr0708_resume/state_08/watch.log | cut -c1-1200
ls -l $R/mtr0708_resume/state_08; cat $R/mtr0708_resume/state_08/WATCH_DONE.json 2>/dev/null | cut -c1-1500; echo
echo "== chain of 07: last lines, its state folder, no launch of 07"
tail -n 3 $R/mtr0708_chain/state_07/chain.log | cut -c1-500
ls -l $R/mtr0708_chain/state_07
ls -d $R/control/cl829-mtr-nuplan-s20261007/runner-* $R/runs/cl829-mtr-nuplan-s20261007-* 2>&1 | cut -c1-200
echo "== watcher of 07"; tail -n 1 $R/mtr0708_resume/state_07/watch.log | cut -c1-400
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Is
echo READ_DONE
