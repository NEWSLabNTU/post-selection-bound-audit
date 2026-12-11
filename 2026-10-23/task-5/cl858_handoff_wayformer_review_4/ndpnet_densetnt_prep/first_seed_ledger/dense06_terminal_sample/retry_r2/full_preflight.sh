set -eu
date -Is
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
df -B1 "$W"
nvidia-smi --query-gpu=uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
if test -e "$W/ledger_densetnt_20261006"; then ls -la "$W/ledger_densetnt_20261006"; else echo OUTPUT_ABSENT; fi
sha256sum "$W/entry/predict_ledger_133.py" "$W/entry/run_ledger_133.sh" "$W/checkpoints/densetnt/20261006/last.pt"
