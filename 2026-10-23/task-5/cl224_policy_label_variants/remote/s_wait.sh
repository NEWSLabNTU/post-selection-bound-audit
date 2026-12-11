V=/home/thsxw/cl131/policy_pipeline_v1_2_cl224
for i in $(seq 1 340); do grep -q "^all_done=1" $V/run.rc 2>/dev/null && break; sleep 10; done
date -Iseconds
cat $V/run.rc
for r in own additive loso_mean; do echo "-- $r"; head -5 $V/logs/${r}_vs_v11_diff.txt; grep -E "Elapsed|Maximum resident|Exit status" $V/logs/$r.time; tail -2 $V/logs/$r.stderr; done
sha256sum $V/logs/v11_planted_r_sha256.txt $V/logs/own_sha256.txt $V/logs/additive_sha256.txt $V/logs/loso_mean_sha256.txt
cat $V/logs/diag_additive_sha256.txt $V/logs/diag_loso_mean_sha256.txt
echo === end
