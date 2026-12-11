#!/usr/bin/env bash
# CL471 local data pipeline (v2, supplement 02 of 2026-11-22 00:53).
# Every 10 min: probe 10.4.42.241 (behind NEWSLAB442) and 10.2.15.142 (behind NEWSLAB215) with ssh BatchMode, ConnectTimeout=15.
# An unreachable host skips the round (no exit).  Two consecutive failed probes behind one VPN -> `rasdial <name>` for that VPN only
# (saved credentials, no input possible); a credential error (691/703 or a credential prompt) stops reconnecting that VPN for the night;
# after 3 consecutive failed reconnects, at most one attempt per hour.  Log: ../raw/vpn_reconnect.log.
# Data path unchanged from v1: CL447 PASS receipts on 243 -> xfer_batch.sh (resumable chunks, manifest vs receipt) -> marker on 142.
# After all 20 batches are transferred the loop keeps running for the probes/reconnects only.
export MSYS_NO_PATHCONV=1
HERE=$(cd "$(dirname "$0")" && pwd); RAW="$HERE/../raw"; DONE="$RAW/pipeline_done.txt"; touch "$DONE"
VLOG="$RAW/vpn_reconnect.log"
K="$HERE/known_hosts_142"; O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15"
S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
LOGPY="python $(cygpath -w "$HERE/../../cl131_post_seed2_tools/phase_b/ssh_log.py")"; RECEIPTS_W=$(cygpath -w "$HERE/s_receipts.sh")
declare -A PF RF LASTTRY STOPPED   # probe failures, reconnect failures, last attempt epoch, stopped-for-credentials, per VPN
for v in NEWSLAB442 NEWSLAB215; do PF[$v]=0; RF[$v]=0; LASTTRY[$v]=0; STOPPED[$v]=0; done

vlog() { echo "$(date -Iseconds) $*" >> "$VLOG"; }

probe() {  # $1 = 241 | 142
  if [ "$1" = 241 ]; then ssh $O thsxw@10.4.42.241 true < /dev/null > /dev/null 2>&1
  else ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142 true < /dev/null > /dev/null 2>&1; fi
}

reconnect() {  # $1 = VPN name
  local v=$1 now; now=$(date +%s)
  if [ "${STOPPED[$v]}" = 1 ]; then vlog "$v skip: stopped after a credential error, waiting for the user"; return; fi
  if [ "${RF[$v]}" -ge 3 ] && [ $((now - LASTTRY[$v])) -lt 3600 ]; then vlog "$v skip: backoff (${RF[$v]} consecutive failures, last try $((now - LASTTRY[$v])) s ago)"; return; fi
  LASTTRY[$v]=$now
  local out rc first
  out=$(timeout 180 rasdial.exe "$v" < /dev/null 2>&1); rc=$?
  first=$(printf '%s\n' "$out" | tr -d '\r' | grep -v '^\s*$' | head -1)
  printf '%s' "$first" | grep -qiE 'pass|user ?name|credential|token|cookie' && first='<first line withheld: looks credential-related>'
  if printf '%s' "$out" | grep -qE '\b(691|703)\b' || printf '%s' "$out" | grep -qiE 'user ?name|password'; then
    STOPPED[$v]=1; RF[$v]=$((RF[$v] + 1)); vlog "$v rasdial rc=$rc first='$first' -> needs credentials; no further reconnect of $v tonight"; return
  fi
  if [ "$rc" = 0 ]; then RF[$v]=0; vlog "$v rasdial rc=0 first='$first'"
  else RF[$v]=$((RF[$v] + 1)); vlog "$v rasdial rc=$rc first='$first' (consecutive failures ${RF[$v]})"; fi
}

check() {  # $1 = host key, $2 = VPN name; returns 0 if reachable
  if probe "$1"; then
    [ "${PF[$2]}" -gt 0 ] && vlog "$2 probe $1 ok again after ${PF[$2]} failed probe(s)"
    PF[$2]=0; return 0
  fi
  PF[$2]=$((PF[$2] + 1)); vlog "$2 probe $1 FAILED (consecutive ${PF[$2]})"
  [ "${PF[$2]}" -ge 2 ] && reconnect "$2"
  return 1
}

while true; do
  echo "--- tick $(date -Iseconds)"
  ok241=1; check 241 NEWSLAB442 || ok241=0
  ok142=1; check 142 NEWSLAB215 || ok142=0
  if [ $ok241 = 0 ]; then echo "241 unreachable: round skipped (no exit)"; sleep 600; continue; fi
  if [ "$(wc -l < "$DONE")" -lt 20 ]; then
    $LOGPY 10.4.42.243 --script "$RECEIPTS_W" --timeout 300 2>/dev/null | grep '^PASSED ' > "$RAW/passed_latest.txt"
    n=$(wc -l < "$RAW/passed_latest.txt"); echo "passed batches: $n; done: $(wc -l < "$DONE")"
    pending=$(while read -r _ b p s m; do grep -qx "$p" "$DONE" || echo "$p"; done < "$RAW/passed_latest.txt" | wc -l)
    if [ "$pending" -gt 0 ] && [ $ok142 = 0 ]; then echo "142 unreachable: $pending pending batch(es) wait for the next round"; sleep 600; continue; fi
    while read -r _ batch product size manifest; do
      grep -qx "$product" "$DONE" && continue
      echo "=== $product start $(date -Iseconds)"
      if bash "$HERE/xfer_batch.sh" "$product" "$size" "$manifest" 3 < /dev/null; then
        $S142 "nvidia-smi -L >/dev/null; mkdir -p /tmp3/thsxw_wf/xfer/markers && echo $manifest > /tmp3/thsxw_wf/xfer/markers/$product.verified" < /dev/null && echo "$product" >> "$DONE"
        echo "=== $product verified $(date -Iseconds)"
      else
        echo "=== $product transfer FAILED rc=$? $(date -Iseconds) (will retry next round; resumable)"
      fi
      if ! probe 241 || ! probe 142; then echo "a host became unreachable after $product: rest of round skipped"; break; fi
    done < "$RAW/passed_latest.txt"
    [ "$(wc -l < "$DONE")" -ge 20 ] && echo "ALL 20 TRANSFERRED $(date -Iseconds); loop continues for VPN probes only"
  fi
  sleep 600
done
