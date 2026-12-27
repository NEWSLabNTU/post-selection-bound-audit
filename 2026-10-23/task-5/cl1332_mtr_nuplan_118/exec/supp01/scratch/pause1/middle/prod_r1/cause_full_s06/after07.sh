# seed 06 after seed 07 (owner 2026-12-24): waits for the end of the cause run of seed 07, then runs run_r2.sh once
P=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/supp01/scratch/pause1/middle/prod_r1
cd $P/cause_full_s06 || exit 2
exec 8> AFTER07.lock
true
echo "$(date -Is) waiting for seed 07"
for I in $(seq 1 2880); do
  grep -q 'CAUSE_END s07 JUDGE_EXIT' $P/cause_full_s07/RUN.log && break
  sleep 1
done
if ! grep -q 'CAUSE_END s07 JUDGE_EXIT 0$' $P/cause_full_s07/RUN.log; then echo "$(date -Is) AFTER07_END seed 07 did not end with five of five, seed 06 not started"; exit 1; fi
echo "$(date -Is) seed 07 ended, start of run_r2.sh"
bash run_r2.sh >> RUN_r2.log 2>&1 < /dev/null
RC=$?
echo "$(date -Is) AFTER07_END run_r2 exit $RC"
exit $RC
