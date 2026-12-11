#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source /root/miniconda3/etc/profile.d/conda.sh
conda activate /root/autodl-tmp/envs/skillformer
cd /root/autodl-tmp/skillformer-project
python "$SCRIPT_DIR/preflight.py"
mkdir -p diagnostic_logs
LOG="diagnostic_logs/r2_cutoff_sensitivity_$(date +%Y%m%d_%H%M%S).log"
set +e
{
  time python -u -m diagnostics run \
    --pools diagnostic_pools_val_v1 \
    --checkpoint 'output/wayformer.skill_only/version_3/checkpoints/epoch=64-val_loss=0.1399.ckpt' \
    --vae-weights pth/trajectory_vae_8d_best.pth \
    --scene-ids "$SCRIPT_DIR/scene_ids.json" \
    --output diagnostic_r2_cutoff_sensitivity_v1 \
    --device cuda:0 \
    --epsilon-num 0.000001 \
    --baseline-repeats 3 \
    --level2 --cutoffs 60 full --max-r 2 \
    --exact-limit 500000 --beam-width 8 \
    --random-repeats 1 --ordering-repeats 0 --seed 42
} 2>&1 | tee -a "$LOG"
run_status=${PIPESTATUS[0]}
printf 'Run exit code: %s\n' "$run_status" | tee -a "$LOG"
exit "$run_status"
