#!/usr/bin/env bash
# CL465: transfer each "PRODUCT SIZE MANIFEST" line of a queue file sequentially (resumable per batch via its ledger).
HERE=$(cd "$(dirname "$0")" && pwd)
while read -r p s m; do
  [ -z "$p" ] && continue
  echo "=== $p start $(date -Iseconds)"
  bash "$HERE/xfer_batch.sh" "$p" "$s" "$m" 3 < /dev/null; echo "=== $p end rc=$? $(date -Iseconds)"
done < "$1"
echo QUEUE_DONE
