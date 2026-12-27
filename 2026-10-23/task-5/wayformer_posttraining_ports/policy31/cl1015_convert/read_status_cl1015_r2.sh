#!/usr/bin/env bash
set -eu
nvidia-smi
date -Is
b=/home/thsxw/cl788
d="$b/wayformer_nuplan_policy31_convert_cl1015_a01"
o="$b/wayformer_nuplan_policy31_formal_20261211_a01"
for p in PID.json JOB.json; do if test -s "$d/$p"; then printf 'RECORD %s\n' "$p"; cat "$d/$p"; printf '\n'; fi; done
if test -s "$d/ACCESS_LOG_SNAPSHOT.bin"; then sha256sum "$d/ACCESS_LOG_SNAPSHOT.bin"; fi
if test -f "$d/stdout.ts.log"; then
  grep -E 'WF31_(RUNTIME_CHECKED|.*(SNAPSHOT|LOG_HASH|COUNT|31_SLOT|PRECHECK|PROJECT|SCORE_OPEN|CONVERT|ASSEMBL))|"slice_header_sha256"' "$d/stdout.ts.log" || true
  if test -s "$d/EXIT.json"; then tail -n 30 "$d/stdout.ts.log"; fi
fi
if test -s "$d/EXIT.json"; then echo EXIT_JSON; cat "$d/EXIT.json"; printf '\n'; fi
if test -s "$o/CONVERSION_RECEIPT.json"; then echo CONVERSION_RECEIPT; sha256sum "$o/CONVERSION_RECEIPT.json"; cat "$o/CONVERSION_RECEIPT.json"; printf '\n'; fi
