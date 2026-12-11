#!/usr/bin/env bash
# Re-derivation of review finding START_R3-1 (inside WSL, no namespace needed; touches only its own new records directory).  Fixed before run.
# The exact check of start r3 line 287 under `set -u -o pipefail -C`, 300 times each on an environ file of about 1.5 KiB and of about 9 KiB,
# with TMPDIR first.  Prints how many runs the check failed although TMPDIR is correct.  Judges nothing.
set -u -o pipefail -C
D="$1"; mkdir "$D" || exit 2
TMPD=/tmp3/thsxw_wf/formal_tmp
mk() { { printf 'TMPDIR=%s\0' "$TMPD"; for i in $(seq 1 "$2"); do printf 'FILLER_%04d=%080d\0' "$i" 0; done; } > "$D/$1"; }
mk small 15
mk large 100
for f in small large; do
  fails=0
  for i in $(seq 1 300); do tr '\0' '\n' < "$D/$f" | grep -qxF "TMPDIR=$TMPD" || fails=$((fails + 1)); done
  echo "SIGPIPE_DIAG environ=$f bytes=$(wc -c < "$D/$f") runs=300 check_failed=$fails"
done
