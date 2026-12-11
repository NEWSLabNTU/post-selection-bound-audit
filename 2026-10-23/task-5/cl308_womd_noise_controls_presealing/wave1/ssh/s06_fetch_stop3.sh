nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 fetch: receipts, counts and summaries only (gate JSON receipts, status logs, admission/monitor logs).
# Per-scene maps (IDENTITY_MAP.jsonl, V_*.jsonl), predictions and indexes stay on 241; only their SHA-256 is printed.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work
cd "$W" || exit 3
sha256sum gates/* 2>/dev/null
ls -la gates
FILES=$(ls gates/GATE_*.json gates/CODE_PIN.json gates/SEED_SEAL_*.json gates/ACCEPT_*.json gates/DENIAL_TEST.json gates/INSPECT_ROSTER.json status/stages.log status/admission.jsonl status/monitor.jsonl logs/k.log logs/pseudo.log logs/reh_r.log logs/reh_v.log logs/reh_pos_N1_0.log logs/reh_pos_N1b_3.log logs/reh_pos_N2_1.log logs/r_20261006.log status/RESUME_w1r2.json status/STOP_r_20261006 status/chain_A3.out status/chain_B.out status/chain_B2.out status/chain_B3.out status/k.rc status/k.start status/k.end status/pseudo.rc status/pseudo.start status/pseudo.end status/reh_r.rc status/reh_v.rc status/reh_pos_N1_0.rc status/reh_pos_N1b_3.rc status/reh_pos_N2_1.rc status/r_20261006.rc status/r_20261006.start status/r_20261006.end 2>/dev/null)
echo "=== fetch list"; echo "$FILES"
echo "=== B64 BEGIN"
tar -cf - $FILES | base64 -w 0
echo
echo "=== B64 END"
