nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 fetch: receipts, counts and summaries only (gate JSON receipts, status logs, admission/monitor logs).
# Per-scene maps (IDENTITY_MAP.jsonl, V_*.jsonl), predictions and indexes stay on 241; only their SHA-256 is printed.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work
cd "$W" || exit 3
sha256sum gates/* 2>/dev/null
ls -la gates
FILES=$(ls gates/GATE_*.json gates/CODE_PIN.json gates/SEED_SEAL_*.json gates/ACCEPT_*.json gates/DENIAL_TEST.json gates/INSPECT_ROSTER.json status/stages.log status/admission.jsonl status/monitor.jsonl gates/GUARD_CHANGE_RECORD.json status/H5GUARD.jsonl status/RESUME_w1r2.json logs/r_2026100*.log logs/v_2026100*.log logs/pin.log logs/pincheck.log logs/smoke_a1.log logs/seal_*.log logs/accept_*.log status/*.start status/*.end status/*.rc smoke/SMOKE_RESULT_a1.json 2>/dev/null)
echo "=== fetch list"; echo "$FILES"
echo "=== B64 BEGIN"
tar -cf - $FILES | base64 -w 0
echo
echo "=== B64 END"
