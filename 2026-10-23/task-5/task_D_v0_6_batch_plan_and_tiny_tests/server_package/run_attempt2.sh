#!/usr/bin/env bash
set -euo pipefail
ROOT=/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10
DBROOT=/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2
MAPROOT=/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0
CONFIG="$ROOT/config/isolated_ledger_attempt2.json"
export CUDA_VISIBLE_DEVICES=""
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$ROOT/work/tmp" TMP="$ROOT/work/tmp" TEMP="$ROOT/work/tmp" XDG_CACHE_HOME="$ROOT/work/xdg" MPLCONFIGDIR="$ROOT/work/mpl" NUMBA_CACHE_DIR="$ROOT/work/numba"
mkdir -p "$ROOT/results" "$ROOT/reports" "$ROOT/work/autobot" "$ROOT/work/wayformer" "$ROOT/ledger"
SCHED_PID=""
cleanup(){ rc=$?; set +e; if [ -n "$SCHED_PID" ] && kill -0 "$SCHED_PID" 2>/dev/null; then kill "$SCHED_PID"; wait "$SCHED_PID"; fi; printf '%s\n' "$rc" > "$ROOT/logs/attempt2_controller.exitcode"; date -Ins > "$ROOT/logs/attempt2_controller.finished_at"; trap - EXIT; exit "$rc"; }
trap cleanup EXIT
date -Ins > "$ROOT/logs/attempt2_controller.started_at"
python3 -B "$ROOT/code/write_preconditions_attempt2.py"
test -f "$ROOT/lists/isolated-tiny-01.cbound.json" && test -f "$ROOT/lists/isolated-tiny-02.cbound.json"
test "$(git -C "$ROOT/source/UniTraj_dea7c744_worker_patch" rev-parse HEAD)" = dea7c7447bb5ea68d907ef7e6f50cbcad80e7476
BASE_SHA=$(sha256sum "$ROOT/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py" | awk '{print $1}')
case "$BASE_SHA" in c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3|25ffb558e2b4149ac8b8a2f5c32377264c184af52d882f0d457cdcdb283547ff) ;; *) echo bad_patch_hash >&2; exit 3;; esac
python3 -B "$ROOT/code/C/production_entry.py" --config "$CONFIG" serve </dev/null > "$ROOT/logs/attempt2_scheduler.stdout" 2> "$ROOT/logs/attempt2_scheduler.stderr" &
SCHED_PID=$!
printf '%s\n' "$SCHED_PID" > "$ROOT/logs/attempt2_scheduler.pid"
for i in $(seq 1 100); do [ -S "$ROOT/ledger/isolated_attempt2.sock" ] && break; kill -0 "$SCHED_PID"; sleep 0.1; done
test -S "$ROOT/ledger/isolated_attempt2.sock"
for BATCH in isolated-tiny-01 isolated-tiny-02; do
  LIST="$ROOT/lists/$BATCH.cbound.json"; LIST_SHA=$(sha256sum "$LIST" | awk '{print $1}'); OUT="$ROOT/inputs/$BATCH"
  python3 -B "$ROOT/code/C/production_entry.py" --config "$CONFIG" reserve --task-id "task-d-v0-6-$BATCH" --stage scenes --component isolated_real_tiny_scenarios --output-root "$OUT" --bytes 536870912 > "$ROOT/results/$BATCH.reserve.json"
  TOKEN=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["token"])' "$ROOT/results/$BATCH.reserve.json")
  python3 -B "$ROOT/code/C/production_entry.py" --config "$CONFIG" convert-scenarios --list "$LIST" --list-sha256 "$LIST_SHA" --reservation-token "$TOKEN" --dbroot "$DBROOT" --map-root "$MAPROOT" --output "$OUT" --runtime-root "$OUT/.runtime" > "$ROOT/logs/$BATCH.convert.stdout" 2> "$ROOT/logs/$BATCH.convert.stderr"
done
python3 -B "$ROOT/code/build_runtime_binding.py" --root "$ROOT" --plan-template "$ROOT/code/E/config/read_acceptance_plan.template.json" --mapping-template "$ROOT/code/E/config/scenario_mapping.template.json" --output-plan "$ROOT/config/read_acceptance_plan.json" --output-mapping "$ROOT/inputs/scenario_mapping.json" > "$ROOT/logs/runtime_binding.stdout" 2> "$ROOT/logs/runtime_binding.stderr"
for MODEL in autobot wayformer; do
  (cd "$ROOT/work/$MODEL" && python3 -B "$ROOT/code/E/scripts/run_load_data_read_acceptance.py" --plan "$ROOT/config/read_acceptance_plan.json" --model "$MODEL" --output-json "$ROOT/results/${MODEL}_load.json") > "$ROOT/logs/$MODEL.stdout" 2> "$ROOT/logs/$MODEL.stderr"
  python3 -B "$ROOT/code/verify_data_loaded.py" --runner-result "$ROOT/results/${MODEL}_load.json" --tiny "$ROOT/inputs/tiny_test_batches.json" --mapping "$ROOT/inputs/scenario_mapping.json" --output "$ROOT/reports/${MODEL}_data_loaded.json" > "$ROOT/logs/${MODEL}_data_loaded.stdout" 2> "$ROOT/logs/${MODEL}_data_loaded.stderr"
  python3 -B "$ROOT/code/E/scripts/inspect_native_h5.py" --h5-root "$ROOT/cache/$MODEL" --model "$MODEL" --tiny-batches "$ROOT/inputs/tiny_test_batches.json" --scenario-mapping "$ROOT/inputs/scenario_mapping.json" --output-json "$ROOT/reports/${MODEL}_inspection.json" > "$ROOT/logs/${MODEL}_inspection.stdout" 2> "$ROOT/logs/${MODEL}_inspection.stderr"
done
python3 -B "$ROOT/code/E/scripts/verify_two_model_combined.py" --autobot-json "$ROOT/reports/autobot_inspection.json" --wayformer-json "$ROOT/reports/wayformer_inspection.json" --output-json "$ROOT/reports/two_model_combined.json" > "$ROOT/logs/two_model.stdout" 2> "$ROOT/logs/two_model.stderr"
python3 -B "$ROOT/code/collect_result.py" > "$ROOT/logs/collect.stdout" 2> "$ROOT/logs/collect.stderr"
