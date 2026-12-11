nvidia-smi
# CL992-S3 phase A step 1, 241, read-only: system state, CL211 logs layout, identity list, raw list, converted_v2 layout, env.
# Listings pass through NAMEFILT so that protected names (truth/sealed/... and *_s, <digit>s) are never printed.
NAMEFILT='truth|sealed|confirmation|judgement|_s$|_s/|[0-9]s'
W=/mnt/evo/thsxw/womd_train
L=$W/cl211_logs
echo "=== date"; date -Iseconds
echo "=== nproc"; nproc; uptime
echo "=== df -B1"; df -B1
echo "=== free -b"; free -b
echo "=== gpu apps"; nvidia-smi --query-compute-apps=pid,process_name,used_memory,gpu_uuid --format=csv
echo "=== ps -u thsxw"; ps -u thsxw -o pid,ppid,rss,pcpu,etimes,stat,args --sort=pid | cut -c1-500
echo "=== new dir must not exist"; ls -ld $W/cl992_s3 2>&1; echo "ls_rc=$?"
echo "=== cl211_logs top"; ls -la $L | grep -v -i -E "$NAMEFILT"
echo "=== cl211_logs/shards count"; ls $L/shards | grep -v -i -E "$NAMEFILT" | wc -l
echo "=== cl211_logs/shards/00008"; ls -la $L/shards/00008 | grep -v -i -E "$NAMEFILT"
echo "=== identity list"; ls -la $L/full_sample_identity_manifest.jsonl; sha256sum $L/full_sample_identity_manifest.jsonl; wc -l $L/full_sample_identity_manifest.jsonl
echo "=== identity list first 2 lines"; head -n 2 $L/full_sample_identity_manifest.jsonl | cut -c1-1500
echo "=== womd_resolved.json 00008 sha"; sha256sum $L/shards/00008/womd_resolved.json
echo "=== womd_resolved.json 00008 BEGIN"; cat $L/shards/00008/womd_resolved.json; echo; echo "=== womd_resolved.json 00008 END"
echo "=== nuplan_values.json 00008 sha"; sha256sum $L/shards/00008/nuplan_values.json
echo "=== nuplan_values.json 00008 BEGIN"; cat $L/shards/00008/nuplan_values.json; echo; echo "=== nuplan_values.json 00008 END"
echo "=== raw/training"; ls -la $W/raw/training | grep -v -i -E "$NAMEFILT" | head -12; echo "entries:"; ls $W/raw/training | grep -v -i -E "$NAMEFILT" | wc -l
echo "=== raw hash list"; ls -la $W/raw/training/SHA256SUMS_RAW_TRAIN.txt; sha256sum $W/raw/training/SHA256SUMS_RAW_TRAIN.txt; wc -l $W/raw/training/SHA256SUMS_RAW_TRAIN.txt; head -n 3 $W/raw/training/SHA256SUMS_RAW_TRAIN.txt
echo "=== converted_v2"; ls $W/converted_v2 | grep -v -i -E "$NAMEFILT" | wc -l; ls $W/converted_v2 | grep -v -i -E "$NAMEFILT" | head -3
echo "=== converted_v2/00008"; ls $W/converted_v2/00008 | wc -l; ls -la $W/converted_v2/00008 | grep -v '^-.* sd_waymo' | grep -v -i -E "$NAMEFILT"
echo "=== cache_v2"; ls $W/cache_v2 | grep -v -i -E "$NAMEFILT" | wc -l; ls -la $W/cache_v2/training-00008 | grep -v -i -E "$NAMEFILT"
echo "=== env_stage0_py39_plan2"; ls -la /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python*; /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -V
ls /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages | grep -i -E 'scenarionet|metadrive|waymo|tensorflow|numpy|protobuf' | grep -v -i -E "$NAMEFILT"
echo "=== date end"; date -Iseconds
