#!/bin/bash
# Local synthetic test command record only. No server, real/mini data, GPU or install.
set -u

PYTHON=/home/thsxw/skillformer_envs/sf_server_cu128/bin/python
TOOLS=/mnt/d/Codex/Skillformer/aris-handoff/tools
EVIDENCE=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_091_SCALEOUT_PREPARATION_20261031/FORMAL_SCALEOUT_DRIVER_V1_SYNTHETIC_TEST_ATTEMPT1

test ! -e "$EVIDENCE" || exit 90
mkdir -m 700 "$EVIDENCE" || exit 91

(
  cd "$TOOLS" || exit 92
  "$PYTHON" -E -s -B -c \
    'import platform,sys; print("executable="+sys.executable); print("implementation="+platform.python_implementation()); print("version="+platform.python_version())'
) > "$EVIDENCE/runtime.txt" 2> "$EVIDENCE/runtime.stderr.txt"
runtime_rc=$?
printf '%s\n' "$runtime_rc" > "$EVIDENCE/runtime.exit_code.txt"

if test "$runtime_rc" -eq 0; then
  (
    cd "$TOOLS" || exit 92
    "$PYTHON" -E -s -B -m unittest -v test_formal_scaleout_driver_v1.py
  ) > "$EVIDENCE/test.stdout.bin" 2> "$EVIDENCE/test.stderr.bin"
  test_rc=$?
else
  : > "$EVIDENCE/test.stdout.bin"
  printf 'runtime check failed before synthetic tests\n' > "$EVIDENCE/test.stderr.bin"
  test_rc=93
fi
printf '%s\n' "$test_rc" > "$EVIDENCE/test.exit_code.txt"
printf 'server_contact=false real_or_mini_data_read=false installation=false gpu=false\n' \
  > "$EVIDENCE/scope.txt"
exit "$test_rc"
