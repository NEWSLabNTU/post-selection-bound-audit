#!/usr/bin/env bash
set -euo pipefail
ROOT=/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10
DBROOT=/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2
MAPROOT=/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0
UNITRAJ_SOURCE=/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj
export CUDA_VISIBLE_DEVICES=""
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$ROOT/work/tmp" TMP="$ROOT/work/tmp" TEMP="$ROOT/work/tmp"
export XDG_CACHE_HOME="$ROOT/work/xdg" MPLCONFIGDIR="$ROOT/work/mpl" NUMBA_CACHE_DIR="$ROOT/work/numba"
mkdir -p "$ROOT/logs" "$ROOT/evidence" "$ROOT/results" "$ROOT/reports" "$ROOT/work/tmp" "$ROOT/work/xdg" "$ROOT/work/mpl" "$ROOT/work/numba" "$ROOT/ledger"
SCHED_PID=""
cleanup() {
  rc=$?
  set +e
  if [ -n "$SCHED_PID" ] && kill -0 "$SCHED_PID" 2>/dev/null; then
    kill "$SCHED_PID"
    wait "$SCHED_PID"
  fi
  printf '%s\n' "$rc" > "$ROOT/logs/controller.exitcode"
  date -Ins > "$ROOT/logs/controller.finished_at"
  trap - EXIT
  exit "$rc"
}
trap cleanup EXIT
date -Ins > "$ROOT/logs/controller.started_at"
python3 -B "$ROOT/code/write_preconditions.py"
python3 -B "$ROOT/code/bind_tiny.py" --source "$ROOT/inputs/selected_a_rows.json" --dbroot "$DBROOT" --output-dir "$ROOT/lists" > "$ROOT/logs/bind.stdout" 2> "$ROOT/logs/bind.stderr"
test ! -e "$ROOT/source/UniTraj_dea7c744_worker_patch"
mkdir -p "$ROOT/source"
cp -a "$UNITRAJ_SOURCE" "$ROOT/source/UniTraj_dea7c744_worker_patch"
git -C "$ROOT/source/UniTraj_dea7c744_worker_patch" apply "$ROOT/code/E/patches/base_dataset_explicit_workers.patch"
git -C "$ROOT/source/UniTraj_dea7c744_worker_patch" rev-parse HEAD > "$ROOT/evidence/unitraj_commit.txt"
sha256sum "$ROOT/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py" > "$ROOT/evidence/patched_base_dataset.sha256"
python3 -B "$ROOT/code/C/production_entry.py" --config "$ROOT/config/isolated_ledger.json" serve </dev/null > "$ROOT/logs/scheduler.stdout" 2> "$ROOT/logs/scheduler.stderr" &
SCHED_PID=$!
printf '%s\n' "$SCHED_PID" > "$ROOT/logs/scheduler.pid"
for i in $(seq 1 100); do
  [ -S "$ROOT/ledger/isolated.sock" ] && break
  kill -0 "$SCHED_PID"
  sleep 0.1
done
test -S "$ROOT/ledger/isolated.sock"
for BATCH in isolated-tiny-01 isolated-tiny-02; do
  LIST="$ROOT/lists/$BATCH.cbound.json"
  LIST_SHA=$(sha256sum "$LIST" | awk '{print $1}')
  OUT="$ROOT/inputs/$BATCH"
  python3 -B "$ROOT/code/C/production_entry.py" --config "$ROOT/config/isolated_ledger.json" reserve --task-id "task-d-v0-6-$BATCH" --stage scenes --component isolated_real_tiny_scenarios --output-root "$OUT" --bytes 536870912 > "$ROOT/results/$BATCH.reserve.json"
  TOKEN=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["token"])' "$ROOT/results/$BATCH.reserve.json")
  python3 -B "$ROOT/code/C/production_entry.py" --config "$ROOT/config/isolated_ledger.json" convert-scenarios --list "$LIST" --list-sha256 "$LIST_SHA" --reservation-token "$TOKEN" --dbroot "$DBROOT" --map-root "$MAPROOT" --output "$OUT" --runtime-root "$OUT/.runtime" > "$ROOT/logs/$BATCH.convert.stdout" 2> "$ROOT/logs/$BATCH.convert.stderr"
done
python3 -B "$ROOT/code/build_runtime_binding.py" --root "$ROOT" --plan-template "$ROOT/code/E/config/read_acceptance_plan.template.json" --mapping-template "$ROOT/code/E/config/scenario_mapping.template.json" --output-plan "$ROOT/config/read_acceptance_plan.json" --output-mapping "$ROOT/inputs/scenario_mapping.json" > "$ROOT/logs/runtime_binding.stdout" 2> "$ROOT/logs/runtime_binding.stderr"
for MODEL in autobot wayformer; do
  mkdir -p "$ROOT/work/$MODEL"
  (cd "$ROOT/work/$MODEL" && python3 -B "$ROOT/code/E/scripts/run_load_data_read_acceptance.py" --plan "$ROOT/config/read_acceptance_plan.json" --model "$MODEL" --output-json "$ROOT/results/${MODEL}_load.json") > "$ROOT/logs/$MODEL.stdout" 2> "$ROOT/logs/$MODEL.stderr"
  python3 -B "$ROOT/code/verify_data_loaded.py" --runner-result "$ROOT/results/${MODEL}_load.json" --tiny "$ROOT/inputs/tiny_test_batches.json" --mapping "$ROOT/inputs/scenario_mapping.json" --output "$ROOT/reports/${MODEL}_data_loaded.json" > "$ROOT/logs/${MODEL}_data_loaded.stdout" 2> "$ROOT/logs/${MODEL}_data_loaded.stderr"
  python3 -B "$ROOT/code/E/scripts/inspect_native_h5.py" --h5-root "$ROOT/cache/$MODEL" --model "$MODEL" --tiny-batches "$ROOT/inputs/tiny_test_batches.json" --scenario-mapping "$ROOT/inputs/scenario_mapping.json" --output-json "$ROOT/reports/${MODEL}_inspection.json" > "$ROOT/logs/${MODEL}_inspection.stdout" 2> "$ROOT/logs/${MODEL}_inspection.stderr"
done
python3 -B "$ROOT/code/E/scripts/verify_two_model_combined.py" --autobot-json "$ROOT/reports/autobot_inspection.json" --wayformer-json "$ROOT/reports/wayformer_inspection.json" --output-json "$ROOT/reports/two_model_combined.json" > "$ROOT/logs/two_model.stdout" 2> "$ROOT/logs/two_model.stderr"
python3 -B "$ROOT/code/collect_result.py" > "$ROOT/logs/collect.stdout" 2> "$ROOT/logs/collect.stderr"
