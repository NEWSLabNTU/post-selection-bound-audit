nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 read-only: server unit-test summary and the rehearsal stage-0 (synthetic object IDs) summary lines.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
echo "== tests summary"
grep -E "^(FAIL|ERROR):|^Ran |^OK|^FAILED" $R/logs/tests.log
grep -E "CHECK .* FAIL$" $R/logs/tests.log | cut -c1-260
echo "checks_pass=$(grep -c 'PASS$' $R/logs/tests.log)"
echo "== stage0 (rehearsal, synthetic object IDs)"
cat $R/runs/chain/driver/stage0.stderr | tail -5
ls -la $R/runs/chain/stage0
grep -E '"(object_ids_source|stop_reason|P_del|G_direct|consistent|z|N_joint_per_draw)"' $R/runs/chain/stage0/stage0.json | head -40
date -Iseconds
echo === end
