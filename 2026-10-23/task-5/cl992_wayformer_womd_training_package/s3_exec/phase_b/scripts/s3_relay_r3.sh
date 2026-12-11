#!/usr/bin/env bash
# CL992-S3 phase B step 3 (plan r3 order item 4): stream converted_v2/<shard> from 241 through this PC (no PC disk) into
# 142, one shard at a time, after relaying the P2m manifest (241 cl992_s3/manifests/converted_v2.sha256) to 142
# womd_v1/manifests/.  Derived from phase A scripts/s3_relay.sh (9e0e27b1...), itself after CL465 xfer_batch.sh
# (1e89a2ca...; dispatch section 8: a streamed relay that cannot go through a wrapper).  Changes against phase A:
#   1. G1: every send's 142 side first runs the deployed gate reader (s3_throttle_r3.py gate, 9f7f515c...).  "running":
#      true -> it prints GATE_HOLD and exits 9 before any write; the relay logs a hold, sleeps S3_HOLD_SLEEP (600 s) and
#      sends again; a hold is not an attempt.  No "running" field -> GATE_ERROR, exit 10, counted as a failed attempt.
#   2. The 142-side extraction runs at nice 19 / ionice best-effort 7 (dispatch section 7 "Running"), as the 241 read did.
#   3. The P2m manifest is relayed first, by the same function, as item "manifest".
#   4. Every command sent is written to LEDGER_DIR/<item>.a<attempt>.cmd (dispatch section 8: every command kept).
# Nothing is deleted: each attempt extracts into its own staging directory; a verified one is renamed into place, a failed
# one is kept and listed.  P4 (per-file digests on 142) and X2 run afterwards in a 142 wrapper call.
# usage: bash s3_relay_r3.sh SHARD_LIST LEDGER_DIR
# Stand-in on the PC: S3_STANDIN=1 SRC_PARENT=<dir> DST_PARENT=<dir> SRC_MPARENT=<dir> DST_MPARENT=<dir>
#   S3_GATECMD='<command printing a gate reading>' bash s3_relay_r3.sh LIST LEDGER_DIR
export MSYS_NO_PATHCONV=1
LIST=$1; RAW=$2
mkdir -p "$RAW"; LEDGER="$RAW/relay_ledger.jsonl"; touch "$LEDGER"
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4"
if [ "${S3_STANDIN:-0}" = 1 ]; then
  S241="bash -c"; S142="bash -c"; SRC=$SRC_PARENT; DST=$DST_PARENT; SRCM=$SRC_MPARENT; DSTM=$DST_MPARENT
  NICE=""; NICE142=""; GATECMD=$S3_GATECMD
else
  HERE=$(cd "$(dirname "$0")" && pwd)
  K="$HERE/../../../../cl465_a100_repack/remote/known_hosts_142"
  S241="ssh $O thsxw@10.4.42.241"
  S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
  SRC=/mnt/evo/thsxw/womd_train/converted_v2; DST=/tmp3/thsxw_wf/womd_v1/converted
  SRCM=/mnt/evo/thsxw/womd_train/cl992_s3/manifests; DSTM=/tmp3/thsxw_wf/womd_v1/manifests
  NICE="nice -n 19 ionice -c2 -n7"; NICE142="nice -n 19 ionice -c2 -n7"
  GATECMD="nice -n 19 /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/womd_v1/code/s3_throttle_r3.py gate"
fi
echo "{\"event\":\"start\",\"t\":\"$(date -Iseconds)\",\"standin\":\"${S3_STANDIN:-0}\"}" >> "$LEDGER"

# relay_one ITEM SRC_PARENT NAME DST_PARENT: returns 0 when NAME is in place under DST_PARENT and verified.
relay_one() {
  local item=$1 src=$2 name=$3 dst=$4 attempt=0 holds=0
  if grep -q "\"item\":\"$item\",\"status\":\"ok\"" "$LEDGER"; then return 0; fi
  while [ "$attempt" -lt 3 ]; do
    local n=$((attempt + 1)) st="$dst/.staging/$name.a$((attempt + 1))"
    local t0; t0=$(date +%s)
    local A="cd $src && $NICE tar -cf - $name | tee >(sha256sum | cut -c1-64 >&2); wait"
    local B="G=\$($GATECMD 2>&1); case \"\$G\" in *'\"running\": false'*) ;; *'\"running\": true'*) echo GATE_HOLD; exit 9;; *) echo GATE_ERROR; exit 10;; esac; mkdir -p $dst/.staging && mkdir $st && tee >(sha256sum | cut -c1-64 > $st.sha) | $NICE142 tar -C $st -xf -; r=\${PIPESTATUS[*]}; sleep 1; echo \$(cat $st.sha) \$r"
    printf 'A %s\nB %s\nT %s\n' "$A" "$B" "$(date -Iseconds)" > "$RAW/$item.a$n.h$holds.cmd"
    $S241 "bash -c $(printf %q "$A")" 2> "$RAW/$item.a$n.h$holds.src_sha" | $S142 "bash -c $(printf %q "$B")" > "$RAW/$item.a$n.h$holds.dst"
    local rc=("${PIPESTATUS[@]}")
    local srcsha dsts r1 r2
    srcsha=$(tr -d '\r\n ' < "$RAW/$item.a$n.h$holds.src_sha" | grep -oE '[0-9a-f]{64}' | head -1)
    read -r dsts r1 r2 < "$RAW/$item.a$n.h$holds.dst"
    local secs=$(( $(date +%s) - t0 ))
    if [ "$dsts" = GATE_HOLD ]; then
      holds=$((holds + 1))
      echo "{\"item\":\"$item\",\"status\":\"hold\",\"attempt\":$n,\"holds\":$holds,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "item $item: GATE_HOLD (a CL807 cpu-shard runs on 142); nothing written; hold $holds"
      sleep "${S3_HOLD_SLEEP:-600}"
      continue
    fi
    attempt=$n
    if [ "${rc[0]}" = 0 ] && [ "${rc[1]}" = 0 ] && [ "$r1" = 0 ] && [ "$r2" = 0 ] && [ -n "$srcsha" ] && [ "$srcsha" = "$dsts" ]; then
      printf 'M %s\n' "test ! -e $dst/$name && mv $st/$name $dst/$name" >> "$RAW/$item.a$n.h$holds.cmd"
      if $S142 "test ! -e $dst/$name && mv $st/$name $dst/$name"; then
        echo "{\"item\":\"$item\",\"status\":\"ok\",\"attempt\":$n,\"holds\":$holds,\"stream_sha\":\"$srcsha\",\"secs\":$secs,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
        echo "item $item ok attempt $n ${secs}s"
        return 0
      fi
      echo "{\"item\":\"$item\",\"status\":\"fail\",\"attempt\":$n,\"reason\":\"rename refused or target exists\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "item $item: target exists or rename failed; stop"; exit 4
    fi
    echo "{\"item\":\"$item\",\"status\":\"fail\",\"attempt\":$n,\"rc\":\"${rc[*]} $r1 $r2\",\"src\":\"$srcsha\",\"dst\":\"$dsts\",\"secs\":$secs,\"kept\":\"$st\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
    echo "item $item attempt $n FAILED rc=${rc[*]} $r1 $r2 src=$srcsha dst=$dsts (staging kept: $st)"
    sleep "${S3_RETRY_SLEEP:-20}"
  done
  echo "GIVING UP at item $item"; echo "{\"event\":\"giveup\",\"item\":\"$item\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"; exit 3
}

relay_one manifest "$SRCM" converted_v2.sha256 "$DSTM"
for s in $(grep -v '^#' "$LIST" | tr -d '\r'); do
  relay_one "$s" "$SRC" "$s" "$DST"
done
echo "{\"event\":\"end\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
echo DONE_RELAY
