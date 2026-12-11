#!/usr/bin/env bash
set -euo pipefail
PARENT=/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10
SOURCE="$PARENT/attempt3"
ROOT="$PARENT/attempt4"
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$ROOT/work/tmp" TMP="$ROOT/work/tmp" TEMP="$ROOT/work/tmp" XDG_CACHE_HOME="$ROOT/work/xdg" MPLCONFIGDIR="$ROOT/work/mpl" NUMBA_CACHE_DIR="$ROOT/work/numba"
mkdir -p "$ROOT/config" "$ROOT/inputs" "$ROOT/logs" "$ROOT/evidence" "$ROOT/results" "$ROOT/reports" "$ROOT/work/tmp" "$ROOT/work/xdg" "$ROOT/work/mpl" "$ROOT/work/numba" "$ROOT/work/autobot" "$ROOT/work/wayformer"
cp "$SOURCE/inputs/tiny_test_batches.json" "$ROOT/inputs/tiny_test_batches.json"
cp "$SOURCE/inputs/scenario_mapping.json" "$ROOT/inputs/scenario_mapping.json"
cleanup(){ rc=$?; set +e; printf '%s\n' "$rc" > "$ROOT/logs/controller.exitcode"; date -Ins > "$ROOT/logs/controller.finished_at"; trap - EXIT; exit "$rc"; }
trap cleanup EXIT
date -Ins > "$ROOT/logs/controller.started_at"
"$PY" -B "$PARENT/code/build_read_retry_plan.py" > "$ROOT/logs/build_plan.stdout" 2> "$ROOT/logs/build_plan.stderr"
for MODEL in autobot wayformer; do
  (cd "$ROOT/work/$MODEL" && "$PY" -B "$PARENT/code/E/scripts/run_load_data_read_acceptance.py" --plan "$ROOT/config/read_acceptance_plan.json" --model "$MODEL" --output-json "$ROOT/results/${MODEL}_load.json") > "$ROOT/logs/$MODEL.stdout" 2> "$ROOT/logs/$MODEL.stderr"
  "$PY" -B "$PARENT/code/verify_data_loaded.py" --runner-result "$ROOT/results/${MODEL}_load.json" --tiny "$ROOT/inputs/tiny_test_batches.json" --mapping "$ROOT/inputs/scenario_mapping.json" --output "$ROOT/reports/${MODEL}_data_loaded.json" > "$ROOT/logs/${MODEL}_data_loaded.stdout" 2> "$ROOT/logs/${MODEL}_data_loaded.stderr"
  "$PY" -B "$PARENT/code/E/scripts/inspect_native_h5.py" --h5-root "$ROOT/cache/$MODEL" --model "$MODEL" --tiny-batches "$ROOT/inputs/tiny_test_batches.json" --scenario-mapping "$ROOT/inputs/scenario_mapping.json" --output-json "$ROOT/reports/${MODEL}_inspection.json" > "$ROOT/logs/${MODEL}_inspection.stdout" 2> "$ROOT/logs/${MODEL}_inspection.stderr"
done
"$PY" -B "$PARENT/code/E/scripts/verify_two_model_combined.py" --autobot-json "$ROOT/reports/autobot_inspection.json" --wayformer-json "$ROOT/reports/wayformer_inspection.json" --output-json "$ROOT/reports/two_model_combined.json" > "$ROOT/logs/two_model.stdout" 2> "$ROOT/logs/two_model.stderr"
"$PY" -B "$PARENT/code/collect_result_attempt4.py" > "$ROOT/logs/collect.stdout" 2> "$ROOT/logs/collect.stderr"
