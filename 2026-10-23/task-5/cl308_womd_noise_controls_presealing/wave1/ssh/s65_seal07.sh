nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
T=/home/thsxw/cl131/cl308_womd_noise_w1
date -Ins; grep -E "seal_20261007|accept_20261007" $T/work/status/stages.log; grep -vE "Warning|append" $T/work/logs/seal_20261007.log | cut -c1-260; sha256sum $T/work/gates/SEED_SEAL_20261007.json $T/work/gates/SEED_MANIFEST_20261007.jsonl; ls $T/work/status | grep -E "STOP|YIELD"; tail -n 2 $T/work/status/H5GUARD.jsonl | cut -c1-200
echo === end
