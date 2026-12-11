#!/usr/bin/env bash
# CL992-S3 phase B step 7 (P8) inputs: stream two items from 241 through this PC (no PC disk, no 241 write) into 142
# womd_v1/p8, after the pattern of s3_relay_r3.sh (dispatch section 8: a streamed relay through raw ssh).
#   ref    : 241 womd_train/cl211_logs/full_sample_identity_manifest.jsonl (the AutoBot reference identity list;
#            expected stream digest 9ca2b31f..., the --ref-sha of P8)    -> 142 womd_v1/p8/ref/full_sample_identity_manifest.jsonl
#   abkeys : ab_keys_241.py run on 241 with its program on ssh stdin (python -I -B -), identity rows of the 100 AutoBot
#            roots in shard-list order, through the deployed 241 s3checks_r2.py (expected 2bd635a0..., the digest
#            deployed on 142)                                            -> 142 womd_v1/p8/ab_keys_all.jsonl
# Each send: the 142 side first runs the deployed CL807 gate scan (s3_controller_wf_r4a.py --gate-shards-once, which
# also appends to the shared gate_scans_log); a running gate shard -> GATE_HOLD, nothing written, wait 600 s, send again.
# The 142 side writes into womd_v1/p8/.staging/<name>.a<n> and records the received digest; a verified attempt (both
# stream digests equal, every exit 0, item-specific checks below) is renamed into place, never over an existing file.
# A failed attempt is kept and listed; nothing is deleted.  Every command sent goes to LEDGER_DIR/<item>.a<n>.h<h>.cmd.
# Item checks: ref -> stream digest == 9ca2b31f...; abkeys -> ABKEYS_MODULE digest == 2bd635a0..., ABKEYS_DONE roots=100.
# usage: bash p8_inputs_relay.sh SHARD_LIST LEDGER_DIR
export MSYS_NO_PATHCONV=1
set -u
LIST=$1; RAW=$2
mkdir -p "$RAW"; LEDGER="$RAW/relay_ledger.jsonl"; touch "$LEDGER"
HERE=$(cd "$(dirname "$0")" && pwd)
TOOL="$HERE/ab_keys_241.py"
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4"
K="$HERE/../../../../cl465_a100_repack/remote/known_hosts_142"
S241="ssh $O thsxw@10.4.42.241"
S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
PY241=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
CODE241=/mnt/evo/thsxw/womd_train/cl992_s3/code
CACHE241=/mnt/evo/thsxw/womd_train/cache_v2
REFDIR241=/mnt/evo/thsxw/womd_train/cl211_logs
W=/tmp3/thsxw_wf/womd_v1
NICE="nice -n 19 ionice -c2 -n7"
REF_SHA=9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c
MOD_SHA=2bd635a083bc5faca57c69267489db8279e9c0f56c9f8e63b5ad234fd48bc29f
GATE="cd $W/code && /home/thsxw/cl464/venv310/bin/python -B s3_controller_wf_r4a.py controller_142.json --gate-shards-once"
SHARDS=$(grep -v '^#' "$LIST" | tr -d '\r' | tr '\n' ' ')
NSH=$(echo $SHARDS | wc -w)
[ "$NSH" = 100 ] || { echo "STOP: shard list has $NSH entries"; exit 2; }
echo "{\"event\":\"start\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"

# relay_one ITEM NAME DST_DIR SRC_CMD STDIN_FILE: returns 0 when NAME is in place under DST_DIR and verified.
relay_one() {
  local item=$1 name=$2 dst=$3 A=$4 stdin=$5 attempt=0 holds=0
  if grep -q "\"item\":\"$item\",\"status\":\"ok\"" "$LEDGER"; then echo "item $item already ok"; return 0; fi
  while [ "$attempt" -lt 3 ]; do
    local n=$((attempt + 1)) st="$dst/.staging/$name.a$((attempt + 1))"
    local t0; t0=$(date +%s)
    local B="$GATE > /dev/stderr; G=\$?; case \$G in 0) ;; 8) echo GATE_HOLD; exit 9;; *) echo GATE_ERROR \$G; exit 10;; esac; mkdir -p $dst/.staging && test ! -e $st && test ! -e $dst/$name && tee >(sha256sum | cut -c1-64 > $st.sha) > $st; r=\$?; sleep 1; echo \$(cat $st.sha) \$r \$(wc -l < $st)"
    printf 'A %s\nB %s\nSTDIN %s\nT %s\n' "$A" "$B" "$stdin" "$(date -Iseconds)" > "$RAW/$item.a$n.h$holds.cmd"
    $S241 "bash -c $(printf %q "$A")" < "$stdin" 2> "$RAW/$item.a$n.h$holds.src_err" | $S142 "bash -c $(printf %q "$B")" > "$RAW/$item.a$n.h$holds.dst" 2> "$RAW/$item.a$n.h$holds.dst_err"
    local rc=("${PIPESTATUS[@]}")
    local srcsha dsts r1 nl
    srcsha=$(grep '^STREAM_SHA ' "$RAW/$item.a$n.h$holds.src_err" | grep -oE '[0-9a-f]{64}' | head -1)
    read -r dsts r1 nl < "$RAW/$item.a$n.h$holds.dst"
    local secs=$(( $(date +%s) - t0 ))
    if [ "$dsts" = GATE_HOLD ]; then
      holds=$((holds + 1))
      echo "{\"item\":\"$item\",\"status\":\"hold\",\"attempt\":$n,\"holds\":$holds,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "item $item: GATE_HOLD (a CL807 cpu-shard runs on 142); nothing written; hold $holds"
      sleep 600
      continue
    fi
    attempt=$n
    local extra=ok
    if [ "$item" = ref ]; then
      [ "$srcsha" = "$REF_SHA" ] || extra="stream digest $srcsha is not the reference digest"
    else
      grep -q "^ABKEYS_MODULE .* sha256=$MOD_SHA\$" "$RAW/$item.a$n.h$holds.src_err" || extra="241 s3checks_r2.py digest differs"
      grep -q '^ABKEYS_DONE roots=100 ' "$RAW/$item.a$n.h$holds.src_err" || extra="${extra}; no ABKEYS_DONE roots=100"
    fi
    if [ "${rc[0]}" = 0 ] && [ "${rc[1]}" = 0 ] && [ "$r1" = 0 ] && [ -n "$srcsha" ] && [ "$srcsha" = "$dsts" ] && [ "$extra" = ok ]; then
      printf 'M %s\n' "test ! -e $dst/$name && mv $st $dst/$name" >> "$RAW/$item.a$n.h$holds.cmd"
      if $S142 "test ! -e $dst/$name && mv $st $dst/$name && sha256sum $dst/$name" > "$RAW/$item.a$n.h$holds.final"; then
        echo "{\"item\":\"$item\",\"status\":\"ok\",\"attempt\":$n,\"holds\":$holds,\"stream_sha\":\"$srcsha\",\"lines\":$nl,\"secs\":$secs,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
        echo "item $item ok attempt $n lines $nl ${secs}s sha $srcsha"
        return 0
      fi
      echo "{\"item\":\"$item\",\"status\":\"fail\",\"attempt\":$n,\"reason\":\"rename refused or target exists\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "item $item: target exists or rename failed; stop"; exit 4
    fi
    echo "{\"item\":\"$item\",\"status\":\"fail\",\"attempt\":$n,\"rc\":\"${rc[*]} $r1\",\"src\":\"$srcsha\",\"dst\":\"$dsts\",\"extra\":\"$extra\",\"secs\":$secs,\"kept\":\"$st\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
    echo "item $item attempt $n FAILED rc=${rc[*]} $r1 src=$srcsha dst=$dsts extra=[$extra] (staging kept: $st)"
    sleep 20
  done
  echo "GIVING UP at item $item"; echo "{\"event\":\"giveup\",\"item\":\"$item\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"; exit 3
}

AREF="set -o pipefail; cd $REFDIR241 && $NICE cat full_sample_identity_manifest.jsonl | tee >(sha256sum | sed 's/^/STREAM_SHA /' >&2); r=\$?; wait; exit \$r"
AKEYS="set -o pipefail; cd /mnt/evo/thsxw && $NICE $PY241 -I -B - $CODE241 $CACHE241 $SHARDS | tee >(sha256sum | sed 's/^/STREAM_SHA /' >&2); r=\$?; wait; exit \$r"
relay_one ref full_sample_identity_manifest.jsonl "$W/p8/ref" "$AREF" /dev/null
relay_one abkeys ab_keys_all.jsonl "$W/p8" "$AKEYS" "$TOOL"
echo "{\"event\":\"end\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
echo DONE_P8_RELAY
