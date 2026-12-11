#!/bin/bash
# CL436 supplement 10: assemble the stop report from its body and the raw final scan. Creates one new file; never overwrites.
set -eu -C
cd "$(dirname "$0")/.."
OUT=../STOP_REPORT_CL436_SUPPLEMENT_10_C02.md
BODY=report/STOP_REPORT_BODY.md
SCAN=records/S07_scan_final.txt
if [ -e "$OUT" ]; then echo "STOP: output exists: $OUT"; exit 3; fi
test -s "$BODY"
test -s "$SCAN"
{
  cat "$BODY"
  echo '~~~~text'
  cat "$SCAN"
  echo '~~~~'
} > "$OUT"
sha256sum "$BODY" "$SCAN" "$OUT"
