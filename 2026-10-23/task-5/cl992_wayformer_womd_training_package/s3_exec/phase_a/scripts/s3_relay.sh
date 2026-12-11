#!/usr/bin/env bash
# CL992-S3 phase B step 3: stream converted_v2/<shard> from 241 through this PC (no PC disk) into 142, one shard at a time.
# Derived from CL465 xfer_batch.sh (1e89a2ca...): raw ssh with the options of the two wrappers, nice 19 / ionice c2 n7 on
# the read side, a ledger of finished shards as the resume point, the tar stream's sha256 taken at both ends, 3 attempts.
# Nothing is deleted: each attempt extracts into its own staging directory; a verified one is renamed into place, a failed
# one is kept and listed.  The per-file acceptance check (P4) is a separate step: s3checks.py manifest on 142 against the
# 241-side manifest of the same shard.
# usage: bash s3_relay.sh SHARD_LIST LEDGER_DIR
# Stand-in rehearsal on the PC: S3_STANDIN=1 SRC_PARENT=<dir> DST_PARENT=<dir> bash s3_relay.sh LIST LEDGER_DIR
export MSYS_NO_PATHCONV=1
LIST=$1; RAW=$2
mkdir -p "$RAW"; LEDGER="$RAW/relay_ledger.jsonl"; touch "$LEDGER"
HERE=$(cd "$(dirname "$0")" && pwd)
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4"
if [ "${S3_STANDIN:-0}" = 1 ]; then
  S241="bash -c"; S142="bash -c"; SRC=$SRC_PARENT; DST=$DST_PARENT; NICE=""
else
  K="$HERE/../../../../cl465_a100_repack/remote/known_hosts_142"
  S241="ssh $O thsxw@10.4.42.241"
  S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
  SRC=/mnt/evo/thsxw/womd_train/converted_v2; DST=/tmp3/thsxw_wf/womd_v1/converted; NICE="nice -n 19 ionice -c2 -n7"
fi
echo "{\"event\":\"start\",\"t\":\"$(date -Iseconds)\",\"standin\":\"${S3_STANDIN:-0}\"}" >> "$LEDGER"
for s in $(grep -v '^#' "$LIST" | tr -d '\r'); do
  if grep -q "\"shard\":\"$s\",\"status\":\"ok\"" "$LEDGER"; then continue; fi
  for attempt in 1 2 3; do
    st="$DST/.staging/$s.a$attempt"
    t0=$(date +%s)
    A="cd $SRC && $NICE tar -cf - $s | tee >(sha256sum | cut -c1-64 >&2); wait"
    B="mkdir -p $DST/.staging && mkdir $st && tee >(sha256sum | cut -c1-64 > $st.sha) | tar -C $st -xf -; r=\${PIPESTATUS[*]}; sleep 1; echo \$(cat $st.sha) \$r"
    $S241 "bash -c $(printf %q "$A")" 2> "$RAW/$s.a$attempt.src_sha" | $S142 "bash -c $(printf %q "$B")" > "$RAW/$s.a$attempt.dst"
    rc=("${PIPESTATUS[@]}")
    src=$(tr -d '\r\n ' < "$RAW/$s.a$attempt.src_sha" | grep -oE '[0-9a-f]{64}' | head -1)
    read -r dst r1 r2 < "$RAW/$s.a$attempt.dst"
    secs=$(( $(date +%s) - t0 ))
    if [ "${rc[0]}" = 0 ] && [ "${rc[1]}" = 0 ] && [ "$r1" = 0 ] && [ "$r2" = 0 ] && [ -n "$src" ] && [ "$src" = "$dst" ]; then
      if $S142 "test ! -e $DST/$s && mv $st/$s $DST/$s"; then
        echo "{\"shard\":\"$s\",\"status\":\"ok\",\"attempt\":$attempt,\"stream_sha\":\"$src\",\"secs\":$secs,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
        echo "shard $s ok attempt $attempt ${secs}s"
        break
      fi
      echo "{\"shard\":\"$s\",\"status\":\"fail\",\"attempt\":$attempt,\"reason\":\"rename refused or target exists\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "shard $s: target exists or rename failed; stop"; exit 4
    fi
    echo "{\"shard\":\"$s\",\"status\":\"fail\",\"attempt\":$attempt,\"rc\":\"${rc[*]} $r1 $r2\",\"src\":\"$src\",\"dst\":\"$dst\",\"secs\":$secs,\"kept\":\"$st\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
    echo "shard $s attempt $attempt FAILED rc=${rc[*]} $r1 $r2 src=$src dst=$dst (staging kept: $st)"
    sleep "${S3_RETRY_SLEEP:-20}"
  done
  grep -q "\"shard\":\"$s\",\"status\":\"ok\"" "$LEDGER" || { echo "GIVING UP at shard $s"; echo "{\"event\":\"giveup\",\"shard\":\"$s\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"; exit 3; }
done
echo "{\"event\":\"end\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
echo DONE_RELAY
