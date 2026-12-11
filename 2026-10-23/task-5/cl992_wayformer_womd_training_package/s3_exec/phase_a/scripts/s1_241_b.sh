nvidia-smi -L
# CL992-S3 phase A step 1 (b), 241, read-only: where CL211's per-file records are, its config audit, its code digests.
NAMEFILT='truth|sealed|confirmation|judgement|_s$|_s/|[0-9]s'
W=/mnt/evo/thsxw/womd_train
L=$W/cl211_logs
echo "=== date"; date -Iseconds
for d in code dependency_evidence final_runtime full_code repilot_a; do echo "=== cl211_logs/$d"; ls -la $L/$d | grep -v -i -E "$NAMEFILT"; done
echo "=== cl211_logs/code/*"; for d in $L/code/*/; do echo "--- $d"; ls -la "$d" | grep -v -i -E "$NAMEFILT" | head -40; done
echo "=== repilot_a/*"; for d in $L/repilot_a/*/; do echo "--- $d"; ls -la "$d" | grep -v -i -E "$NAMEFILT" | head -10; done
echo "=== names matching manifest/sha256 under cl211_logs (depth 4)"
find $L -maxdepth 4 -type d \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name '*[0-9]s*' \) -prune -o -type f \( -iname '*manifest*' -o -iname '*sha256*' -o -iname '*inventory*' -o -iname '*checksum*' \) -printf '%s %p\n' 2>&1 | grep -v -i -E "$NAMEFILT" | grep -v '/shards/[0-9]*/sample_identity_manifest.jsonl' | grep -v '/shards/[0-9]*/writer_identity_manifest.jsonl'
echo "=== per-shard identity manifests count"; ls $L/shards/*/sample_identity_manifest.jsonl | wc -l
echo "=== names matching manifest/sha256 under converted_v2 (depth 2)"
find $W/converted_v2 -maxdepth 2 -type f \( -iname '*manifest*' -o -iname '*sha256*' -o -iname '*.txt' -o -iname '*.json' \) -printf '%s %p\n' 2>&1 | grep -v -i -E "$NAMEFILT" | head -20
find $W/converted_v2 -maxdepth 2 -type f -name 'conversion_stats.json' | wc -l
echo "=== config_audit.json 00008"; sha256sum $L/shards/00008/config_audit.json; cat $L/shards/00008/config_audit.json; echo
echo "=== conversion_stats.json 00008"; cat $W/converted_v2/00008/conversion_stats.json; echo
echo "=== full_code digests"; cd $L/full_code && sha256sum * 2>&1
echo "=== womd_resolved.json digests (100 shards)"; sha256sum $L/shards/*/womd_resolved.json | awk '{print $1}' | sort | uniq -c | sort -rn | head -5
echo "=== date end"; date -Iseconds
