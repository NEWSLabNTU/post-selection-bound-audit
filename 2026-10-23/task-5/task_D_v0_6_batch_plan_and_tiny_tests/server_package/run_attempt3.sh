#!/usr/bin/env bash
set -euo pipefail
PARENT=/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10
ROOT="$PARENT/attempt3"
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python
DBROOT=/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2
MAPROOT=/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0
CONFIG="$ROOT/config/isolated_ledger.json"
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$ROOT/work/tmp" TMP="$ROOT/work/tmp" TEMP="$ROOT/work/tmp" XDG_CACHE_HOME="$ROOT/work/xdg" MPLCONFIGDIR="$ROOT/work/mpl" NUMBA_CACHE_DIR="$ROOT/work/numba"
mkdir -p "$ROOT" "$ROOT/config" "$ROOT/inputs" "$ROOT/logs" "$ROOT/evidence" "$ROOT/results" "$ROOT/reports" "$ROOT/work/tmp" "$ROOT/work/xdg" "$ROOT/work/mpl" "$ROOT/work/numba" "$ROOT/work/autobot" "$ROOT/work/wayformer" "$ROOT/ledger"
cp "$PARENT/config/isolated_ledger_attempt3.json" "$CONFIG"
cp "$PARENT/inputs/selected_a_rows.json" "$ROOT/inputs/selected_a_rows.json"
cp "$PARENT/inputs/tiny_test_batches.json" "$ROOT/inputs/tiny_test_batches.json"
SCHED_PID=""
cleanup(){ rc=$?; set +e; if [ -n "$SCHED_PID" ] && kill -0 "$SCHED_PID" 2>/dev/null; then kill "$SCHED_PID"; wait "$SCHED_PID"; fi; printf '%s\n' "$rc" > "$ROOT/logs/controller.exitcode"; date -Ins > "$ROOT/logs/controller.finished_at"; trap - EXIT; exit "$rc"; }
trap cleanup EXIT
date -Ins > "$ROOT/logs/controller.started_at"
"$PY" -B "$PARENT/code/write_preconditions_attempt3.py"
"$PY" -B "$PARENT/code/bind_tiny.py" --source "$ROOT/inputs/selected_a_rows.json" --dbroot "$DBROOT" --output-dir "$ROOT/lists" > "$ROOT/logs/bind.stdout" 2> "$ROOT/logs/bind.stderr"
BASE_SHA=$(sha256sum "$PARENT/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py" | awk '{print $1}')
case "$BASE_SHA" in c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3|25ffb558e2b4149ac8b8a2f5c32377264c184af52d882f0d457cdcdb283547ff) ;; *) exit 3;; esac
"$PY" -B "$PARENT/code/C/production_entry.py" --config "$CONFIG" serve </dev/null > "$ROOT/logs/scheduler.stdout" 2> "$ROOT/logs/scheduler.stderr" & SCHED_PID=$!; echo "$SCHED_PID" > "$ROOT/logs/scheduler.pid"
for i in $(seq 1 100); do [ -S "$ROOT/ledger/isolated.sock" ] && break; kill -0 "$SCHED_PID"; sleep 0.1; done
test -S "$ROOT/ledger/isolated.sock"
for BATCH in isolated-tiny-01 isolated-tiny-02; do
  LIST="$ROOT/lists/$BATCH.cbound.json"; LIST_SHA=$(sha256sum "$LIST"|awk '{print $1}'); OUT="$ROOT/inputs/$BATCH"
  "$PY" -B "$PARENT/code/C/production_entry.py" --config "$CONFIG" reserve --task-id "task-d-v0-6-attempt3-$BATCH" --stage scenes --component isolated_real_tiny_scenarios --output-root "$OUT" --bytes 536870912 > "$ROOT/results/$BATCH.reserve.json"
  TOKEN=$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1]))["token"])' "$ROOT/results/$BATCH.reserve.json")
  "$PY" -B "$PARENT/code/C/production_entry.py" --config "$CONFIG" convert-scenarios --list "$LIST" --list-sha256 "$LIST_SHA" --reservation-token "$TOKEN" --dbroot "$DBROOT" --map-root "$MAPROOT" --output "$OUT" --runtime-root "$OUT/.runtime" > "$ROOT/logs/$BATCH.convert.stdout" 2> "$ROOT/logs/$BATCH.convert.stderr"
done
"$PY" -B "$PARENT/code/build_runtime_binding.py" --root "$ROOT" --plan-template "$PARENT/code/E/config/read_acceptance_plan.template.json" --mapping-template "$PARENT/code/E/config/scenario_mapping.template.json" --output-plan "$ROOT/config/read_acceptance_plan.json" --output-mapping "$ROOT/inputs/scenario_mapping.json" > "$ROOT/logs/runtime_binding.stdout" 2> "$ROOT/logs/runtime_binding.stderr"
for MODEL in autobot wayformer; do
  (cd "$ROOT/work/$MODEL" && "$PY" -B "$PARENT/code/E/scripts/run_load_data_read_acceptance.py" --plan "$ROOT/config/read_acceptance_plan.json" --model "$MODEL" --output-json "$ROOT/results/${MODEL}_load.json") > "$ROOT/logs/$MODEL.stdout" 2> "$ROOT/logs/$MODEL.stderr"
  "$PY" -B "$PARENT/code/verify_data_loaded.py" --runner-result "$ROOT/results/${MODEL}_load.json" --tiny "$ROOT/inputs/tiny_test_batches.json" --mapping "$ROOT/inputs/scenario_mapping.json" --output "$ROOT/reports/${MODEL}_data_loaded.json" > "$ROOT/logs/${MODEL}_data_loaded.stdout" 2> "$ROOT/logs/${MODEL}_data_loaded.stderr"
  "$PY" -B "$PARENT/code/E/scripts/inspect_native_h5.py" --h5-root "$ROOT/cache/$MODEL" --model "$MODEL" --tiny-batches "$ROOT/inputs/tiny_test_batches.json" --scenario-mapping "$ROOT/inputs/scenario_mapping.json" --output-json "$ROOT/reports/${MODEL}_inspection.json" > "$ROOT/logs/${MODEL}_inspection.stdout" 2> "$ROOT/logs/${MODEL}_inspection.stderr"
done
"$PY" -B "$PARENT/code/E/scripts/verify_two_model_combined.py" --autobot-json "$ROOT/reports/autobot_inspection.json" --wayformer-json "$ROOT/reports/wayformer_inspection.json" --output-json "$ROOT/reports/two_model_combined.json" > "$ROOT/logs/two_model.stdout" 2> "$ROOT/logs/two_model.stderr"
"$PY" -B "$PARENT/code/collect_result_attempt3.py" > "$ROOT/logs/collect.stdout" 2> "$ROOT/logs/collect.stderr"
