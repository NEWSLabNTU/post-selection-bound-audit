#!/usr/bin/env bash
set -euo pipefail
package_root="/root/autodl-tmp/confirmation_experiment_v1"
workspace="/root/autodl-tmp/confirmation_workspace_v1"
python_bin="/root/autodl-tmp/envs/confirmation/bin/python"
cd "$package_root"
mkdir -p "$workspace/logs"
trap 'run_status=$?; printf "%s\n" "$run_status" > "$workspace/logs/run.exitcode"' EXIT
rm -f "$workspace/logs/run.exitcode"
"$python_bin" -u -m confirmation_experiment_v1 replay \
  --config "$workspace/models.json" --device cuda:0 --output "$workspace/replay"
time "$python_bin" -u -m confirmation_experiment_v1 run \
  --config "$workspace/models.json" --panel "$workspace/panel/panel.json" \
  --pools "$workspace/pools" --replay-gate "$workspace/replay/replay_gate.json" \
  --device cuda:0 --output "$workspace/results"
"$python_bin" -u -m confirmation_experiment_v1 summarize \
  --config "$workspace/models.json" --panel "$workspace/panel/panel.json" \
  --pools "$workspace/pools" --results "$workspace/results" --output "$workspace/tables"
