nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 fetch: receipts, counts and summaries only (gate JSON receipts, status logs, admission/monitor logs).
# Per-scene maps (IDENTITY_MAP.jsonl, V_*.jsonl), predictions and indexes stay on 241; only their SHA-256 is printed.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work
cd "$W" || exit 3
sha256sum gates/* 2>/dev/null
ls -la gates
FILES=$(ls gates/GATE_*.json gates/CODE_PIN.json gates/SEED_SEAL_*.json gates/ACCEPT_*.json gates/DENIAL_TEST.json gates/INSPECT_ROSTER.json status/stages.log status/admission.jsonl status/monitor.jsonl smoke/SMOKE_RESULT.json smoke/SMOKE_DIAG_RESULT.json smoke/cl308_smoke.py smoke/cl308_smoke_diag.py logs/smoke.log logs/smoke_diag.log status/STOP_smoke status/smoke.rc status/smoke_diag.rc status/smoke.start status/smoke.end status/smoke_diag.start status/smoke_diag.end 2>/dev/null)
echo "=== fetch list"; echo "$FILES"
echo "=== B64 BEGIN"
tar -cf - $FILES | base64 -w 0
echo
echo "=== B64 END"
