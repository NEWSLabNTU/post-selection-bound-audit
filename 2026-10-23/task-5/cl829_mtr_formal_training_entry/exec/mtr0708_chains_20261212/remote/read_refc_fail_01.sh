nvidia-smi --query-gpu=index,memory.used --format=csv,noheader; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
# read-only: why MIG acceptance arm ref_c returned 4 (short synthetic-size acceptance run, no evaluation labels)
date -Is
A=/tmp3/thsxw_mtr_formal/mig08_acceptance_20261206
echo "== ref_c folder"; ls -la --time-style=full-iso $A/ref_c
echo "== stdout ref_c"; wc -c $A/ref_c/stdout.log; tail -c 6000 $A/ref_c/stdout.log
echo; echo "== stderr ref_c"; wc -c $A/ref_c/stderr.log; tail -c 6000 $A/ref_c/stderr.log
echo; echo "== restart.json"; cat $A/ref_c/restart.json
echo "== ref_a/runs"; ls -la --time-style=full-iso $A/ref_a/runs
C=$A/ref_a/runs/cl829-nuplan-mig08-ref_a-c
find $C -type f -printf '%TY-%Tm-%Td %TH:%TM %s %p\n' 2>&1 | head -n 60
echo "== lineage c"; tail -n 8 $C/RUN_LINEAGE.jsonl 2>&1 | cut -c1-1500
for f in $C/runs/*/run_events.jsonl $C/runs/*/run_end_record.json; do echo "-- $f"; tail -n 12 $f 2>&1 | cut -c1-1500; done
echo "== lineage a"; cut -c1-400 $A/ref_a/runs/cl829-nuplan-mig08-ref_a-a/RUN_LINEAGE.jsonl | tail -n 12
echo "== control"; ls -la --time-style=full-iso $A/ref_a/control 2>&1; tail -c 1500 $A/ref_a/control/mount_status_c.json 2>&1
echo "== NAS"; ls -la --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/nuplan/mig08_acceptance_20261206 2>&1
echo "== watchers"; pgrep -af "chain_mtr.py|auto_resume_142.py|waiter_mig_b1|accept_mig08" | cut -c1-200
ls -la /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08
date -Is
echo READ_REFC_FAIL_DONE
