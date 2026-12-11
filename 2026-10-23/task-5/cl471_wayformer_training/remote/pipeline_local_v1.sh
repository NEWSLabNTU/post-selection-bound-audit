#!/usr/bin/env bash
# CL471 local data pipeline: every 10 min (after checking 241:22), find CL447 batches with a PASS receipt on 243, transfer each
# new one to 142 with xfer_batch.sh (manifest checked against the receipt), then drop a marker on 142 for the repack daemon.
# Stops (no redial) if 10.4.42.241:22 is unreachable.  State: ../raw/pipeline_done.txt (one product per line).
export MSYS_NO_PATHCONV=1
HERE=$(cd "$(dirname "$0")" && pwd); RAW="$HERE/../raw"; DONE="$RAW/pipeline_done.txt"; touch "$DONE"
K="$HERE/known_hosts_142"; O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15"
S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
LOGPY="python $(cygpath -w "$HERE/../../cl131_post_seed2_tools/phase_b/ssh_log.py")"; RECEIPTS_W=$(cygpath -w "$HERE/s_receipts.sh")
while true; do
  echo "--- tick $(date -Iseconds)"
  if ! timeout 3 bash -c '</dev/tcp/10.4.42.241/22' 2>/dev/null; then echo "STOP: 10.4.42.241:22 unreachable (NEWSLAB442 down?); not redialing"; exit 9; fi
  $LOGPY 10.4.42.243 --script "$RECEIPTS_W" --timeout 300 2>/dev/null | grep '^PASSED ' > "$RAW/passed_latest.txt"
  n=$(wc -l < "$RAW/passed_latest.txt"); echo "passed batches: $n; done: $(wc -l < "$DONE")"
  while read -r _ batch product size manifest; do
    grep -qx "$product" "$DONE" && continue
    echo "=== $product start $(date -Iseconds)"
    if bash "$HERE/xfer_batch.sh" "$product" "$size" "$manifest" 3 < /dev/null; then
      $S142 "nvidia-smi -L >/dev/null; mkdir -p /tmp3/thsxw_wf/xfer/markers && echo $manifest > /tmp3/thsxw_wf/xfer/markers/$product.verified" < /dev/null && echo "$product" >> "$DONE"
      echo "=== $product verified $(date -Iseconds)"
    else
      echo "=== $product transfer FAILED rc=$? $(date -Iseconds) (will retry next tick; resumable)"
    fi
    if ! timeout 3 bash -c '</dev/tcp/10.4.42.241/22' 2>/dev/null; then echo "STOP: 241:22 unreachable after transfer"; exit 9; fi
  done < "$RAW/passed_latest.txt"
  [ "$(wc -l < "$DONE")" -ge 20 ] && { echo "ALL 20 TRANSFERRED $(date -Iseconds)"; exit 0; }
  sleep 600
done
