#!/usr/bin/env bash
# Stand-in rehearsal of s3_relay_r3.sh on the PC (own tooling). v2 of rehearse_relay_r3.sh (0bf4b163...): the fake shard is removed only after the first hold is in the ledger (v1 removed it after 4 s, before the first gate read ran).  usage: bash rehearse_relay_r3.sh OUT_DIR
# Cases: R3-hold-then-pass (a fake cpu-shard process in the gate's proc dir for the first sends, removed after ~4 s:
# holds logged, nothing staged during a hold, then all items relayed and identical); R3-rerun (second run skips every item
# from the ledger); R3-gate-error (the gate command prints no reading: 3 failed attempts, exit 3, nothing renamed).
set -u
export MSYS_NO_PATHCONV=1
OUT=$1
[ -e "$OUT" ] && { echo "refuse: $OUT exists"; exit 2; }
HERE=$(cd "$(dirname "$0")" && pwd)
WIN() { cygpath -m "$1"; }
mkdir -p "$OUT"/src/00000/a "$OUT"/src/00001 "$OUT"/src/00002 "$OUT"/srcm "$OUT"/dst "$OUT"/dstm "$OUT"/proc/4242
printf 'x%.0s' $(seq 1 3000) > "$OUT"/src/00000/a/f1.pkl; printf 'y\n' > "$OUT"/src/00000/f2.json
head -c 200000 /dev/urandom > "$OUT"/src/00001/g.pkl; printf 'z' > "$OUT"/src/00002/h.pkl
printf '%s  %s\n' deadbeef 00000/f2.json > "$OUT"/srcm/converted_v2.sha256
printf 'python3\0/x/run_cl807_s08.py\0cpu-shard\0' > "$OUT"/proc/4242/cmdline
printf '00000\n00001\n00002\n' > "$OUT"/list.txt
G="python -I -B $(WIN "$HERE/s3_throttle_r3.py") gate --proc $(WIN "$OUT/proc")"
run() {  # run LEDGER_DIR GATECMD
  S3_STANDIN=1 SRC_PARENT="$OUT/src" DST_PARENT="$OUT/dst" SRC_MPARENT="$OUT/srcm" DST_MPARENT="$OUT/dstm" \
  S3_GATECMD="$2" S3_HOLD_SLEEP=2 S3_RETRY_SLEEP=0 bash "$HERE/s3_relay_r3.sh" "$OUT/list.txt" "$1"
}
echo "== R3-hold-then-pass"
( for i in $(seq 1 240); do grep -q "\"status\":\"hold\"" "$OUT/ledger/relay_ledger.jsonl" 2>/dev/null && break; sleep 0.5; done; rm -rf "$OUT/proc/4242" ) &
run "$OUT/ledger" "$G"; echo "rc=$?"
wait
echo "holds in ledger: $(grep -c '"status":"hold"' "$OUT/ledger/relay_ledger.jsonl")"
echo "ok items in ledger: $(grep -c '"status":"ok"' "$OUT/ledger/relay_ledger.jsonl")"
echo "staging dirs created during holds (h>0 attempts that staged): $(ls -d "$OUT"/dst/.staging/*.a1 2>/dev/null | wc -l) staged a1 dirs in dst"
diff -r "$OUT/src" "$OUT/dst" -x .staging && echo "DST_IDENTICAL yes" || echo "DST_IDENTICAL no"
cmp "$OUT/srcm/converted_v2.sha256" "$OUT/dstm/converted_v2.sha256" && echo "MANIFEST_IDENTICAL yes"
echo "cmd files: $(ls "$OUT/ledger"/*.cmd | wc -l)"
echo "== R3-rerun"
run "$OUT/ledger" "$G"; echo "rc=$?"
echo "ok items after rerun: $(grep -c '"status":"ok"' "$OUT/ledger/relay_ledger.jsonl")"
echo "== R3-gate-error"
mkdir -p "$OUT/dst2" "$OUT/dstm2"
S3_STANDIN=1 SRC_PARENT="$OUT/src" DST_PARENT="$OUT/dst2" SRC_MPARENT="$OUT/srcm" DST_MPARENT="$OUT/dstm2" \
  S3_GATECMD="echo no-reading" S3_HOLD_SLEEP=2 S3_RETRY_SLEEP=0 bash "$HERE/s3_relay_r3.sh" "$OUT/list.txt" "$OUT/ledger2"; echo "rc=$?"
echo "dstm2 entries: $(ls -A "$OUT/dstm2" | tr '\n' ' ')"
echo "fail lines: $(grep -c '"status":"fail"' "$OUT/ledger2/relay_ledger.jsonl")"
