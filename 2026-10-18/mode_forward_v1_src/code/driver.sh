#!/bin/bash
# mode_forward_v1 (r5) unattended driver. Launched once with:
#   setsid nohup bash code/driver.sh > logs/driver.out 2>&1 < /dev/null &
# Needs no SSH session after launch. Any failure writes a STOPPED line and exits; nothing is retried.
set -u
R=/root/autodl-tmp/mode_forward_v1
PY=/root/autodl-tmp/envs/confirmation/bin/python
cd "$R" || exit 2
mkdir -p logs snapshots
S=logs/stage_status.txt
stamp() { date -u +%FT%TZ; }
printf '%s\tDRIVER\tpid=%s ppid=%s\n' "$(stamp)" "$$" "$PPID" >> pids.tsv
stop() { printf '%s STOPPED stage=%s rc=%s\n' "$(stamp)" "$1" "$2" >> "$S"; exit 1; }
cpu() {
  name=$1; shift
  printf '%s STAGE %s RUNNING\n' "$(stamp)" "$name" >> "$S"
  CUDA_VISIBLE_DEVICES= nice -n 19 bash code/run.sh "$name" "$@"
  rc=$?; [ "$rc" -eq 0 ] || stop "$name" "$rc"
  printf '%s STAGE %s DONE\n' "$(stamp)" "$name" >> "$S"
}
gpu() {
  m=$1; phase=$2; name=${phase}_${m}
  printf '%s STAGE %s RUNNING\n' "$(stamp)" "$name" >> "$S"
  { echo "# before $name $(stamp)"; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > "logs/nvidia_smi_before_$name.txt" 2>&1
  used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1 | tr -d ' ')
  if [ -n "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)" ] || [ "${used:-99999}" -ge 200 ]; then stop "$name(GPU_busy used=${used})" 3; fi
  bash code/run.sh "$name" "$PY" code/forward.py "$m" "$phase"; rc=$?
  { echo "# after $name rc=$rc $(stamp)"; nvidia-smi; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv; } > "logs/nvidia_smi_after_$name.txt" 2>&1
  [ "$rc" -eq 0 ] || stop "$name" "$rc"
  printf '%s STAGE %s DONE\n' "$(stamp)" "$name" >> "$S"
}
cpu env_pre bash code/env.sh
cpu snapshot_before "$PY" code/snapshot.py take "$R/snapshots/before.json.gz"
cpu tests "$PY" code/test_analysis.py "$R/tests/test_output.txt"
cpu precheck_SF "$PY" code/forward.py SF precheck
cpu precheck_WF "$PY" code/forward.py WF precheck
cpu freeze "$PY" code/freeze.py
gpu SF verify
gpu WF verify
gpu SF formal
gpu WF formal
cpu analysis "$PY" code/analysis.py
cpu env_post bash code/env.sh
cpu snapshot_after "$PY" code/snapshot.py take "$R/snapshots/after.json.gz"
cpu snapshot_compare "$PY" code/snapshot.py compare "$R/snapshots/before.json.gz" "$R/snapshots/after.json.gz" "$R/snapshots/compare.json"
cpu report "$PY" code/report.py
cpu sha256sums bash -c 'cd /root/autodl-tmp/mode_forward_v1 && find . -type f ! -name SHA256SUMS ! -name stage_status.txt ! -name pids.tsv ! -name sha256sums.log ! -name driver.out -printf "%P\n" | sort | xargs -d "\n" sha256sum > SHA256SUMS'
printf '%s ALL_COMPLETE\n' "$(stamp)" >> "$S"
