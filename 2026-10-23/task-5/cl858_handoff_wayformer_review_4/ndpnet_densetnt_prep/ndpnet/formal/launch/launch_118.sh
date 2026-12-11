set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
OUT="$R/formal_06_07"
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
GPU=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
if test -e "$OUT"; then
    echo "Existing run root $OUT; no new process"
    exit 1
fi
if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fqx "$GPU"; then
    echo "GPU0 has an active compute process"
    exit 1
fi
mkdir "$OUT"
{
    date --iso-8601=seconds
    echo "sequenced seeds: 20261006 20261007"
    echo "runner: bash $R/two_seed_launcher/run_serial.sh $OUT $C 20261006 20261007"
    echo "model arguments: --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu"
    sha256sum -c <<SHA
1fa15d9b8268833f7ee271144ebdb8c6b95f985f34980a4ecb70808b6e92155c  $R/two_seed_launcher/train_seed.py
ee6905c04d0dff47e02602db6847ccb38de6f8aa9d5330cfd60fe3fe72efc3c7  $R/two_seed_launcher/run_serial.sh
ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576  $R/ndpnet/formal/train_womd.py
51f3db818648101df697853d75a2b45e755ca41cd4cc8c3443353ea6a88b29cc  $R/full_build_receipt.json
0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d  $C/order_20261006.jsonl
2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611  $C/order_20261007.jsonl
SHA
    sha256sum "$R/two_seed_launcher/train_seed.py" "$R/two_seed_launcher/run_serial.sh" "$R/ndpnet/formal/train_womd.py" "$R/full_build_receipt.json" "$C/order_20261006.jsonl" "$C/order_20261007.jsonl"
    python3 - "$R/full_build_receipt.json" /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store <<'PY'
import hashlib, json, sys
from pathlib import Path
report = json.loads(Path(sys.argv[1]).read_text())
root = Path(sys.argv[2])
rows = report["shards"]
if len(rows) != 100:
    raise ValueError("Incomplete shard inventory")
for row in rows:
    path = root / (row["root_id"] + ".sqlite")
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(8 << 20), b""):
            digest.update(chunk)
    if digest.hexdigest() != row["sha256"]:
        raise ValueError(f"Store SHA mismatch: {path}")
    print("STORE_SHA", row["root_id"], digest.hexdigest())
print("STORES_VERIFIED", len(rows), sum(r["bytes"] for r in rows))
PY
    nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
    live=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader)
    if printf '%s\n' "$live" | grep -Fqx "$GPU"; then
        echo "GPU0 acquired another compute process during input verification"
        exit 1
    fi
} >"$OUT/identity.log" 2>&1
nohup bash "$R/two_seed_launcher/run_serial.sh" "$OUT" "$C" 20261006 20261007 >"$OUT/supervisor.log" 2>&1 </dev/null &
pid=$!
echo "$pid" >"$OUT/supervisor.pid"
echo "SUPERVISOR_PID $pid" >>"$OUT/identity.log"
echo "SUPERVISOR_PID $pid"
