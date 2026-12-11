#!/usr/bin/env bash
set -uo pipefail

run_dir="${1:?usage: run_queue_selftest.sh RUN_DIR}"
manager="/mnt/d/Codex/Skillformer/.aris/vendor/aris/skills/experiment-queue/scripts/queue_manager.py"
screen_name="EQ_queue_wiring"
job_pattern="[/]mnt/d/Codex/Skillformer/aris-handoff/pilot/queue_selftest_job.py"
screen_dir="/tmp/aris-screen-$(id -u)-$(basename "$run_dir")"
mkdir -p "$screen_dir"
chmod 700 "$screen_dir"
export ARIS_SCREEN_DIR="$screen_dir"
export SCREENDIR="$screen_dir"

screen_alive() {
  screen -ls 2>/dev/null | grep -Eq "[0-9]+\\.${screen_name}[[:space:]]"
}

cleanup() {
  screen -S "$screen_name" -X quit >/dev/null 2>&1 || true
  pkill -TERM -f "$job_pattern" >/dev/null 2>&1 || true
  for _ in $(seq 1 20); do
    if ! screen_alive && ! pgrep -f "$job_pattern" >/dev/null 2>&1; then
      return 0
    fi
    sleep 0.1
  done
  return 1
}

if screen_alive || pgrep -f "$job_pattern" >/dev/null 2>&1; then
  echo "Refusing to start: the exact self-test screen or process already exists" >&2
  exit 2
fi

trap cleanup EXIT INT TERM
timeout --signal=TERM --kill-after=10s 300s \
  /home/thsxw/miniconda3/envs/wayformer/bin/python -B -u "$manager" \
  --manifest "$run_dir/manifest.json" \
  --state "$run_dir/queue_state.json" \
  --log-dir "$run_dir/logs" \
  --poll 1
run_status=$?

cleanup
cleanup_status=$?
trap - EXIT INT TERM
if [ "$cleanup_status" -ne 0 ]; then
  echo "Self-test cleanup failed: screen or child process remains" >&2
  exit 3
fi
exit "$run_status"
