#!/bin/bash
# Local WSL rehearsal of the dense07 trial scripts, on a stand-in tree at the real path
# /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203 (created inside WSL only). Never run on a server.
# Usage: run_rehearsal.sh <tag> main|waiterfail
# Runs the delivered scripts byte for byte (CR removed as remote133.py does), in the real order:
# 06 launch (the real 06 launcher) -> solo reading -> preflight -> 07 launch -> both reading -> first-window readback
# -> launcher again (must refuse) -> both reading -> stop with a tampered identity (must refuse) -> stop -> solo
# reading -> waiter deploy -> 06 ends -> waiter launches 07 -> 07 ends -> quiescent reading vs full count
# -> readback on a corrupted row (must fail) -> reading with an incomplete last window (must refuse).
# Round 'waiterfail': 06 ends with exit 1 -> the waiter must not launch.
set -u
TAG=$1; ROUND=$2
D=/mnt/d/Codex/2026-10-23/task-5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense07_concurrency
SRC=/mnt/d/Codex/2026-10-23/task-5/cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep
L06=$SRC/first_seed_ledger/dense06_terminal_sample/retry_r2/full_launch.sh
OUT=$D/rehearsal/$TAG
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
mkdir "$OUT" || exit 1
if [ -e "$W" ]; then echo "stand-in tree exists at $W; move it first" | tee "$OUT/ABORT.txt"; exit 1; fi
BIN=$HOME/dense07_standin_bin_$TAG
mkdir -p "$BIN" && cp "$D/rehearsal/standin/nvidia-smi" "$BIN/" && chmod +x "$BIN/nvidia-smi"
export PATH=$BIN:$PATH
mkdir -p $W/native_v1 $W/entry $W/venv/bin $W/runtime/dense06_np1264 $W/checkpoints/densetnt/20261006 $W/checkpoints/densetnt/20261007
cp "$SRC/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl" $W/native_v1/
cp "$D/../bound/run_ledger_133.sh" "$SRC/post_checkpoint_executor/work/shared_actions.py" "$D/rehearsal/standin/predict_ledger_133.py" $W/entry/
ln -s /usr/bin/python3 $W/venv/bin/python
head -c 5907303 /dev/urandom > $W/checkpoints/densetnt/20261006/last.pt
head -c 5907303 /dev/urandom > $W/checkpoints/densetnt/20261007/last.pt
export STANDIN_ADAPTER_SHA=$(grep -o '"entry/predict_ledger_133.py": "[0-9a-f]*"' "$SRC/first_seed_ledger/prep133/manifest.txt" | cut -d'"' -f4)
(cd $W && find . -type f -exec sha256sum {} + | sort -k2) > "$OUT/00_standin_tree.txt"
echo "uname $(uname -r); python $(python3 --version); sqlite $(python3 -c 'import sqlite3;print(sqlite3.sqlite_version)')" >> "$OUT/00_standin_tree.txt"

rs() {  # run one delivered script as remote133.py does: CR removed, stdin to bash -s with args
  local s=$1 n=$2; shift 2
  { echo "START $(date -Is) script $s sha256 $(sha256sum < "$s" | cut -c1-64) args $*"
    tr -d '\r' < "$s" | bash --noprofile --norc -s -- "$@"
    echo "EXIT $? $(date -Is)"; } > "$OUT/$n" 2>&1
}
waitfor() {  # waitfor <seconds> <test command...>
  local n=$1; shift
  for i in $(seq 1 "$n"); do if "$@"; then return 0; fi; sleep 1; done; return 1
}

if [ "$ROUND" = main ]; then
  export STANDIN_ROWS_PER_S=300 STANDIN_MAX_ROWS=10000000 STANDIN_EXIT=0 STANDIN_FINISH_DIR=$OUT
  rs "$L06" 01_launch06.txt
  sleep 8
  rs "$D/scripts/read133.sh" 02_solo_A.txt solo 90
  rs "$D/scripts/preflight133.sh" 03_preflight.txt
  rs "$D/scripts/launch07.sh" 04_launch07.txt
  rs "$D/scripts/read133.sh" 05_both_C.txt both 120
  rs "$D/scripts/readback133.sh" 06_readback07.txt 20261007
  rs "$D/scripts/launch07.sh" 07_launch07_again_mustfail.txt
  rs "$D/scripts/read133.sh" 08_both_D.txt both 120
  R7=$W/runtime/full_densetnt_20261007
  cp $R7/launch.json "$OUT/launch07_original.json"
  python3 - "$W" <<'PY'
import json, sys
from pathlib import Path
w = Path(sys.argv[1])
l6 = json.loads((w / 'runtime/full_densetnt_20261006/launch.json').read_text())
p = w / 'runtime/full_densetnt_20261007/launch.json'
l7 = json.loads(p.read_text())
l7['pid'], l7['start_ticks'] = l6['pid'], l6['start_ticks']  # identity of the 06 supervisor
p.write_text(json.dumps(l7, indent=2))
PY
  rs "$D/scripts/stop07.sh" 09_stop07_tampered_mustfail.txt
  cp "$OUT/launch07_original.json" $R7/launch.json && cmp "$OUT/launch07_original.json" $R7/launch.json && echo restored >> "$OUT/09_stop07_tampered_mustfail.txt"
  rs "$D/scripts/stop07.sh" 10_stop07.txt
  rs "$D/scripts/read133.sh" 11_solo_after_stop.txt solo 60
  export STANDIN_MAX_ROWS=3000
  rs "$D/scripts/deploy_waiter07.sh" 12_deploy_waiter.txt
  sleep 5; touch "$OUT/finish_20261006"; echo "06 told to finish $(date -Is)" >> "$OUT/12_deploy_waiter.txt"
  waitfor 900 test -e $W/runtime/full_densetnt_20261007/finished_at.txt
  echo "07 relaunch finished seen $(date -Is)" > "$OUT/13_waiter_files.txt"
  for f in $W/runtime/waiter_20261007/* $W/runtime/full_densetnt_20261006/{exit_code.txt,finished_at.txt,launch.json} $W/runtime/full_densetnt_20261007/{exit_code.txt,finished_at.txt,launch.json,run.log} $W/ledger_densetnt_20261006/receipt.json $W/ledger_densetnt_20261007/receipt.json; do
    echo "=== $f"; cat "$f"; echo; done >> "$OUT/13_waiter_files.txt" 2>&1
  ls -la $W $W/runtime $W/runtime/trial_20261007 $W/runtime/trial_20261007/* >> "$OUT/13_waiter_files.txt" 2>&1
  rs "$D/scripts/read133.sh" 14_solo_quiescent.txt solo 15
  python3 - "$W" > "$OUT/14b_fullcount_06.txt" <<'PY'
import sqlite3, sys
c = sqlite3.connect(sys.argv[1] + '/ledger_densetnt_20261006/predictions.sqlite')
print('full count', c.execute('select count(*), count(distinct window_id) from predictions').fetchone())
PY
  python3 - "$W" > "$OUT/15_corrupt_note.txt" <<'PY'
import json, sqlite3, sys
w = sys.argv[1]
first = json.loads(open(w + '/native_v1/windows.jsonl').readline())['window_id']
c = sqlite3.connect(w + '/ledger_densetnt_20261006/predictions.sqlite')
top = c.execute("select top_index from predictions where window_id=? and action='S0'", (first,)).fetchone()[0]
c.execute("update predictions set top_index=? where window_id=? and action='S0'", ((top + 1) % 6, first))
c.commit()
print('changed top_index of S0 in window', first, 'from', top, 'to', (top + 1) % 6)
PY
  rs "$D/scripts/readback133.sh" 15_readback06_corrupt_mustfail.txt 20261006
  python3 - "$W" > "$OUT/16_delete_note.txt" <<'PY'
import sqlite3, sys
c = sqlite3.connect(sys.argv[1] + '/ledger_densetnt_20261006/predictions.sqlite')
lines = open(sys.argv[1] + '/native_v1/windows.jsonl').read().splitlines()
import json
ids = [json.loads(x)['window_id'] for x in lines]
present = {r[0] for r in c.execute('select distinct window_id from predictions')}
last = max(i for i, x in enumerate(ids) if x in present)
act = c.execute('select action from predictions where window_id=? limit 1', (ids[last],)).fetchone()[0]
c.execute('delete from predictions where window_id=? and action=?', (ids[last], act))
c.commit()
print('deleted action', act, 'of window index', last, ids[last])
PY
  rs "$D/scripts/read133.sh" 16_solo_incomplete_mustfail.txt solo 15
else
  export STANDIN_ROWS_PER_S=300 STANDIN_MAX_ROWS=5000 STANDIN_EXIT=1 STANDIN_FINISH_DIR=$OUT
  rs "$L06" 01_launch06_exit1.txt
  rs "$D/scripts/deploy_waiter07.sh" 02_deploy_waiter.txt
  waitfor 300 grep -q 'NOT LAUNCHED\|launcher exit' $W/runtime/waiter_20261007/waiter.log
  { for f in $W/runtime/waiter_20261007/waiter.log $W/runtime/full_densetnt_20261006/exit_code.txt; do echo "=== $f"; cat "$f"; done
    echo "=== runtime listing"; ls -la $W/runtime; echo "=== ledger 07 exists?"; test -e $W/ledger_densetnt_20261007 && echo yes || echo no; } > "$OUT/03_waiter_result.txt" 2>&1
fi
echo "rehearsal $TAG $ROUND done $(date -Is)" > "$OUT/99_done.txt"
