#!/bin/bash
set -u
python=/home/thsxw/skillformer_envs/sf_server_cu128/bin/python
tools=/mnt/d/Codex/Skillformer/aris-handoff/tools
evidence=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_093_LOCAL_REPAIRS_20261031/WSL_WORKER_TEST_ATTEMPT1
if [ -e "$evidence" ]; then
    exit 90
fi
mkdir -p "$evidence"
"$python" --version >"$evidence/runtime.stdout.bin" 2>"$evidence/runtime.stderr.bin"
runtime_code=$?
if [ "$runtime_code" -ne 0 ]; then
    printf '%s\n' "$runtime_code" >"$evidence/exit_code.txt"
    exit "$runtime_code"
fi
cd "$tools" || exit 91
PYTHONDONTWRITEBYTECODE=1 "$python" -B -m unittest -v test_formal_scaleout_remote_worker_v2.py >"$evidence/stdout.bin" 2>"$evidence/stderr.bin"
code=$?
printf '%s\n' "$code" >"$evidence/exit_code.txt"
exit "$code"
