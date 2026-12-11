#!/bin/bash
# Local WSL command record v3 only. No server, dataset, installation, or GPU access.
set +e

OUT=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_092_LOCAL_REPAIRS_20261031/SYNTHETIC_TEST_ATTEMPT5
TOOLS=/mnt/d/Codex/Skillformer/aris-handoff/tools
PYTHON=/home/thsxw/skillformer_envs/sf_server_cu128/bin/python

test -d "$OUT" || exit 90
test ! -e "$OUT/stdout.bin" || exit 91
test ! -e "$OUT/stderr.bin" || exit 92
test ! -e "$OUT/exit_code.txt" || exit 93

cd "$TOOLS" || exit 94
"$PYTHON" -E -s -B -m unittest -v \
  test_proc_io_supervisor_v5.py \
  test_proc_io_supervisor_v5_stale_live.py \
  test_formal_parent_pipeline_v3.py \
  test_formal_scaleout_driver_v2.py \
  test_formal_scaleout_remote_worker_v1.py \
  > "$OUT/stdout.bin" 2> "$OUT/stderr.bin"
code=$?
printf '%s\n' "$code" > "$OUT/exit_code.txt"
exit "$code"
