#!/bin/bash
# Local WSL startup/import check only. No server or dataset access.
set -eu

PYTHON=/home/thsxw/skillformer_envs/sf_server_cu128/bin/python
TOOLS=/mnt/d/Codex/Skillformer/aris-handoff/tools
EVIDENCE=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_091_SCALEOUT_PREPARATION_20261031/POST_REVIEW_091_REJECTION_STARTUP_CHECK_ATTEMPT1

test ! -e "$EVIDENCE"
mkdir -m 700 "$EVIDENCE"

run_refusal() {
  name=$1
  tool=$2
  set +e
  /usr/bin/nice -n 19 /usr/bin/timeout -k 5 30 \
    /usr/bin/env -i PATH=/usr/bin:/bin HOME=/tmp LANG=C.UTF-8 LC_ALL=C.UTF-8 \
    TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 \
    /usr/bin/choom -n 1000 -- \
    "$PYTHON" -E -s -B "$tool" \
    > "$EVIDENCE/$name.stdout.bin" 2> "$EVIDENCE/$name.stderr.bin"
  rc=$?
  set -e
  printf '%s\n' "$rc" > "$EVIDENCE/$name.exit_code.txt"
  test "$rc" -eq 2
  grep -q '^REFUSED: usage:' "$EVIDENCE/$name.stderr.bin"
  if grep -q 'ModuleNotFoundError\|formal_frozen_parents_v1' "$EVIDENCE/$name.stderr.bin"; then
    printf '%s helper import failed\n' "$name" >&2
    return 1
  fi
  printf '%s exit=2 helper_import=PASS refusal=PASS\n' "$name"
}

{
  printf 'python=%s\n' "$($PYTHON -E -s -B -c 'import platform; print(platform.python_version())')"
  printf 'invocation_flags=-E -s -B; isolated_flag_absent=true\n'
  run_refusal stat_parent_shards_v3 "$TOOLS/stat_parent_shards_v3.py"
  run_refusal verify_server_parent_map_v4 "$TOOLS/verify_server_parent_map_v4.py"
  printf 'server_contact=false real_or_mini_data_read=false gpu=false\n'
} > "$EVIDENCE/summary.txt" 2> "$EVIDENCE/wrapper.stderr.txt"

printf '0\n' > "$EVIDENCE/wrapper.exit_code.txt"
cat "$EVIDENCE/summary.txt"
