nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2: one stage's receipt and what surrounds it, printed for a local check.  Read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
echo "NOW $(date -Ins)"
echo "RC $(cat "$S/pseudo_w2.rc")"
echo "RECEIPT_SHA $(sha256sum < "$W/gates/GATE_PSEUDOTRUTH.json" | cut -c1-64)"
echo "RECEIPT_B64 $(base64 -w0 "$W/gates/GATE_PSEUDOTRUTH.json")"
if [ -f "$W/gates_wave1/GATE_PSEUDOTRUTH.json" ]; then echo "ARCH_SHA $(sha256sum < "$W/gates_wave1/GATE_PSEUDOTRUTH.json" | cut -c1-64)"; fi
(cd "$T/code" && sha256sum admission.py chain.sh cl308_common.py cl308_config.json cl308_consumer.py cl308_cpu.py cl308_forward.py cl308_gpu.py cl308_kernel.py cl308_trace.py denial_test.py inspect_roster.py sandbox.sh stage.sh tests/__init__.py tests/cl308_reference.py) | sed 's/^/CODE /'
grep -E ' pseudo_w2 ' "$S/stages.log" | sed 's/^/STAGE /'
sed 's/^/LOG /' "$W/logs/pseudo_w2.log"
sed 's/^/H5 /' "$S/H5GUARD.jsonl"
echo "ADMISSION $(tail -n 1 "$S/admission.jsonl")"
echo "STOPS $(ls "$S" | grep -cE '^STOP|^YIELD')"
echo "HOME_AVAIL $(df -B1 --output=avail /home | tail -n 1 | tr -d ' ')"
echo "=== end"
