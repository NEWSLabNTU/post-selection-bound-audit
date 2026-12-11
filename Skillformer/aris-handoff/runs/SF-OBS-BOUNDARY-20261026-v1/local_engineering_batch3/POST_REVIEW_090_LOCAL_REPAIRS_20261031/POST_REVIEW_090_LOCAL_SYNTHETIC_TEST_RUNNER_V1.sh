#!/usr/bin/env bash
set -uo pipefail
evidence=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_090_LOCAL_REPAIRS_20261031/POST_REVIEW_090_LOCAL_SYNTHETIC_TEST_ATTEMPT2_20261031
command=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_090_LOCAL_REPAIRS_20261031/POST_REVIEW_090_LOCAL_SYNTHETIC_TEST_COMMAND_V1.sh
test -d "$evidence"
test ! -e "$evidence/stdout.log"
test ! -e "$evidence/stderr.log"
test ! -e "$evidence/exit_code.txt"
set +e
/bin/bash "$command" >"$evidence/stdout.log" 2>"$evidence/stderr.log"
code=$?
set -e
printf '%s\n' "$code" >"$evidence/exit_code.txt"
exit 0
