# state of the running tests: number of outputs, anything not ended with 0; ends early when the local round is over. Usage: wait.sh <seconds> <round>
M=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt; end=$((SECONDS+$1))
while [ $SECONDS -lt $end ]; do [ -f $M/scratch_1224/logs/$2-q.log ] && grep -q with_without44_itself $M/scratch_1224/logs/$2-q.log && break; sleep 5; done
date +%T; ls $M/first_read_s_donor/records/final34 | wc -l; cat $M/scratch_1224/logs/$2-*.log | grep exit | grep -v "exit 0"; ls D:/Codex/2026-10-23/task-5/cl_mainline_mtr_first_read_20261224 D:/Codex/2026-10-23/task-5/cl1344_mtr_womd_s_donor_20261224 | wc -l
