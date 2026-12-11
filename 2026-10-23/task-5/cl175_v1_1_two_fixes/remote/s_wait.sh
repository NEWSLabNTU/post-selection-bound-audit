V=/home/thsxw/cl131/policy_pipeline_v1_1_cl175
for i in $(seq 1 270); do grep -q "^all_done=1" $V/run.rc 2>/dev/null && break; sleep 10; done
date -Iseconds
cat $V/run.rc; cat $V/logs/repro_diff.txt; head -5 $V/logs/repro_diff_detail.txt
grep -E "Elapsed|Maximum resident|Exit status" $V/logs/planted_r.time
sha256sum $V/logs/v10_planted_r_sha256.txt $V/logs/v11_planted_r_sha256.txt
sha256sum /home/thsxw/cl131/policy_pipeline_v1_0/runs/planted_r/MANIFEST.json $V/runs/planted_r/MANIFEST.json
echo === end
