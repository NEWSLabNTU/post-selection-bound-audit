nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2: digests of what the seal and the reader will bind (audit N01-N04, F03).  Digests only; read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work
echo "NOW $(date -Ins)"
h() { if [ -f "$2" ]; then echo "D $1 $(sha256sum < "$2" | cut -c1-64)"; else echo "D $1 ABSENT"; fi; }
for n in ROSTER P T U K PSEUDOTRUTH R_20261008 V_20261008; do h "gates/GATE_$n.json" "$W/gates/GATE_$n.json"; done
h gates/CODE_PIN.json "$W/gates/CODE_PIN.json"
h gates/IDENTITY_MAP.jsonl "$W/gates/IDENTITY_MAP.jsonl"
h DEVIATION_WAVE2.md "$W/DEVIATION_WAVE2.md"
for f in "$W"/gates_wave1/*; do
  if [ -f "$f" ]; then h "gates_wave1/${f##*/}" "$f"; fi
done
for n in cl308_common.py cl308_config.json sandbox.sh; do h "code_wave1/$n" "$W/gates_wave1/code_wave1/$n"; done
echo "SEAL_FILES $(ls "$W/gates" | grep -c 20261008)"
echo "=== end"
