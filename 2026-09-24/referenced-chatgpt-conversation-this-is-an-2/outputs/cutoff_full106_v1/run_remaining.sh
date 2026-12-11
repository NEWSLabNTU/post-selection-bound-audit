#!/usr/bin/env bash
set -eo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source /root/miniconda3/etc/profile.d/conda.sh
conda activate /root/autodl-tmp/envs/skillformer
set -u
cd /root/autodl-tmp/skillformer-project
# Keep two copies of this launcher from running at once.
exec 9>diagnostic_r2_cutoff_sensitivity_v1/.continuation.lock
flock -n 9 || { echo 'Another continuation launcher is already running.'; exit 1; }
python "$SCRIPT_DIR/check.py" prepare
if python -c 'import json,sys; sys.exit(0 if not json.load(open(sys.argv[1])) else 1)' "$SCRIPT_DIR/remaining_ids.json"; then
  echo 'All 106 scenes are already complete. No inference needed.'
  exit 0
fi
python - <<'PY'
import sys, numpy as np, torch, pytorch_lightning as pl
assert sys.version_info[:3] == (3, 9, 25), sys.version
assert np.__version__ == '2.0.2', np.__version__
assert torch.__version__ == '2.7.1+cu118', torch.__version__
assert pl.__version__ == '2.6.0', pl.__version__
assert torch.cuda.is_available(), 'Start with GPU; cardless mode cannot run inference.'
print('GPU:', torch.cuda.get_device_name(0), flush=True)
PY
mkdir -p diagnostic_logs
LOG="diagnostic_logs/r2_cutoff_full106_$(date +%Y%m%d_%H%M%S).log"
nvidia-smi --query-gpu=name,uuid,driver_version --format=csv | tee -a "$LOG"
set +e
{
  time python -u -m diagnostics run \
    --pools diagnostic_pools_val_v1 \
    --checkpoint 'output/wayformer.skill_only/version_3/checkpoints/epoch=64-val_loss=0.1399.ckpt' \
    --vae-weights pth/trajectory_vae_8d_best.pth \
    --scene-ids "$SCRIPT_DIR/remaining_ids.json" \
    --output diagnostic_r2_cutoff_sensitivity_v1 \
    --device cuda:0 --epsilon-num 0.000001 --baseline-repeats 3 \
    --level2 --cutoffs 60 full --max-r 2 --exact-limit 500000 \
    --beam-width 8 --random-repeats 1 --ordering-repeats 0 --seed 42
} 2>&1 | tee -a "$LOG"
run_status=${PIPESTATUS[0]}
printf 'Run exit code: %s\n' "$run_status" | tee -a "$LOG"
if [ "$run_status" -eq 0 ]; then
  python "$SCRIPT_DIR/check.py" progress
  check_status=$?
  if [ "$check_status" -ne 0 ]; then exit "$check_status"; fi
fi
exit "$run_status"
