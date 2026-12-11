N=/home/thsxw/cl131/cl173_converter; V=/home/thsxw/cl131/policy_pipeline_v1_1
for i in $(seq 1 270); do grep -q "^all_done=1" $N/run.rc 2>/dev/null && break; sleep 10; done
date -Iseconds
cat $V/repro.rc; tail -1 $N/run.rc
cat $V/logs/repro_diff.txt; head -20 $V/logs/repro_diff_detail.txt
for r in planted_r noise_r planted_r_shuf2 noise_r_repeat planted_r_clip5 heavy_r; do echo "$r $(grep Elapsed $V/logs/$r.time)"; done
for r in planted_r noise_r planted_r_shuf2 noise_r_repeat planted_r_clip5 heavy_r; do echo "$r v10_manifest=$(sha256sum < /home/thsxw/cl131/policy_pipeline_v1_0/runs/$r/MANIFEST.json | cut -c1-16) v11_manifest=$(sha256sum < $V/runs/$r/MANIFEST.json | cut -c1-16)"; done
echo === end
