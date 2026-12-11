#!/usr/bin/env bash
# r3 of p8_inputs_relay_r2.sh (e84afe34..., which stays as delivered): the same relay with staging and PC attempt files
# prefixed r3 instead of r2, so a rerun after the 01:12 VPN drop does not meet b09's r2 partial files (kept on 142).
# Items the ledger already records ok (abkeys_b01..b08) are skipped as in r2.
# r2 of p8_inputs_relay.sh (64e45986..., which stays as delivered): CL992-S3 phase B step 7 (P8) inputs, AutoBot keys.
# The reference list is already in place on 142 (r1 ledger, item ref ok at 22:59:56, stream digest 9ca2b31f...) and is
# not sent again.  Changes against r1:
#   1. the 241 reader is ab_keys_241_r3.py (sequential reads at most RATE bytes/s; see its header for why);
#   2. the 100 roots go in 10 items of 10 roots in shard-list order (abkeys_b01..b10 -> 142 womd_v1/p8/ab_keys/bNN.jsonl),
#      so a dropped connection costs one batch and a rerun skips the items the ledger records ok;
#   3. a last item, abkeys_cat, joins b01..b10 in order on 142 into womd_v1/p8/ab_keys_all.jsonl (via .staging, then
#      renamed; never over an existing file) and prints its digest and line count;
#   4. staging and PC attempt files carry the prefix r2 (r1's a1/a2 files stay where they are).
# Each batch send: 142 runs the deployed CL807 gate scan first (s3_controller_wf_r4a.py --gate-shards-once); a running gate
# shard -> GATE_HOLD, nothing written, wait 600 s.  A verified batch (both stream digests equal, every exit 0, module
# digest 2bd635a0..., ABKEYS_DONE roots=10) is renamed into place.  A failed attempt is kept and listed; nothing is
# deleted.  Every command sent goes to LEDGER_DIR/<item>.r2a<n>.h<h>.cmd.
# usage: bash p8_inputs_relay_r2.sh SHARD_LIST LEDGER_DIR RATE_BYTES_PER_S
export MSYS_NO_PATHCONV=1
set -u
LIST=$1; RAW=$2; RATE=$3
mkdir -p "$RAW"; LEDGER="$RAW/relay_ledger.jsonl"; touch "$LEDGER"
HERE=$(cd "$(dirname "$0")" && pwd)
TOOL="$HERE/ab_keys_241_r3.py"
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4"
K="$HERE/../../../../cl465_a100_repack/remote/known_hosts_142"
S241="ssh $O thsxw@10.4.42.241"
S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
PY241=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
CODE241=/mnt/evo/thsxw/womd_train/cl992_s3/code
CACHE241=/mnt/evo/thsxw/womd_train/cache_v2
W=/tmp3/thsxw_wf/womd_v1
NICE="nice -n 19 ionice -c2 -n7"
MOD_SHA=2bd635a083bc5faca57c69267489db8279e9c0f56c9f8e63b5ad234fd48bc29f
GATE="cd $W/code && /home/thsxw/cl464/venv310/bin/python -B s3_controller_wf_r4a.py controller_142.json --gate-shards-once"
ALL=($(grep -v '^#' "$LIST" | tr -d '\r'))
[ "${#ALL[@]}" = 100 ] || { echo "STOP: shard list has ${#ALL[@]} entries"; exit 2; }
echo "{\"event\":\"start_r3\",\"rate\":$RATE,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"

# relay_batch ITEM NAME SHARDS...: returns 0 when NAME is in place under p8/ab_keys and verified.
relay_batch() {
  local item=$1 name=$2; shift 2
  local shards="$*" dst=$W/p8/ab_keys attempt=0 holds=0 nsh=$#
  if grep -q "\"item\":\"$item\",\"status\":\"ok\"" "$LEDGER"; then echo "item $item already ok"; return 0; fi
  local A="set -o pipefail; $NICE $PY241 -I -B - $CODE241 $CACHE241 $RATE $shards | tee >(sha256sum | sed 's/^/STREAM_SHA /' >&2); r=\$?; wait; exit \$r"
  while [ "$attempt" -lt 3 ]; do
    local n=$((attempt + 1)) st="$dst/.staging/$name.r3a$((attempt + 1))" pre="$RAW/$item.r3a$((attempt + 1)).h$holds"
    local t0; t0=$(date +%s)
    local B="$GATE > /dev/stderr; G=\$?; case \$G in 0) ;; 8) echo GATE_HOLD; exit 9;; *) echo GATE_ERROR \$G; exit 10;; esac; mkdir -p $dst/.staging && test ! -e $st && test ! -e $dst/$name && tee >(sha256sum | cut -c1-64 > $st.sha) > $st; r=\$?; sleep 1; echo \$(cat $st.sha) \$r \$(wc -l < $st)"
    printf 'A %s\nB %s\nSTDIN %s\nT %s\n' "$A" "$B" "$TOOL" "$(date -Iseconds)" > "$pre.cmd"
    $S241 "bash -c $(printf %q "$A")" < "$TOOL" 2> "$pre.src_err" | $S142 "bash -c $(printf %q "$B")" > "$pre.dst" 2> "$pre.dst_err"
    local rc=("${PIPESTATUS[@]}")
    local srcsha dsts r1 nl
    srcsha=$(grep '^STREAM_SHA ' "$pre.src_err" | grep -oE '[0-9a-f]{64}' | head -1)
    read -r dsts r1 nl < "$pre.dst"
    local secs=$(( $(date +%s) - t0 ))
    if [ "$dsts" = GATE_HOLD ]; then
      holds=$((holds + 1))
      echo "{\"item\":\"$item\",\"status\":\"hold\",\"attempt\":$n,\"holds\":$holds,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "item $item: GATE_HOLD; nothing written; hold $holds"
      sleep 600
      continue
    fi
    attempt=$n
    local extra=ok
    grep -q "^ABKEYS_MODULE .* sha256=$MOD_SHA\$" "$pre.src_err" || extra="241 s3checks_r2.py digest differs"
    grep -q "^ABKEYS_DONE roots=$nsh " "$pre.src_err" || extra="${extra}; no ABKEYS_DONE roots=$nsh"
    if [ "${rc[0]}" = 0 ] && [ "${rc[1]}" = 0 ] && [ "$r1" = 0 ] && [ -n "$srcsha" ] && [ "$srcsha" = "$dsts" ] && [ "$extra" = ok ]; then
      printf 'M %s\n' "test ! -e $dst/$name && mv $st $dst/$name" >> "$pre.cmd"
      if $S142 "test ! -e $dst/$name && mv $st $dst/$name && sha256sum $dst/$name" > "$pre.final"; then
        echo "{\"item\":\"$item\",\"status\":\"ok\",\"attempt\":$n,\"holds\":$holds,\"stream_sha\":\"$srcsha\",\"lines\":$nl,\"secs\":$secs,\"roots\":\"$shards\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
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

NAMES=""
for b in 01 02 03 04 05 06 07 08 09 10; do
  i=$((10#$b - 1))
  relay_batch "abkeys_b$b" "b$b.jsonl" "${ALL[@]:$((i * 10)):10}"
  NAMES="$NAMES ab_keys/b$b.jsonl"
done
if ! grep -q '"item":"abkeys_cat","status":"ok"' "$LEDGER"; then
  C="cd $W/p8 && test ! -e ab_keys_all.jsonl && test ! -e .staging/ab_keys_all.jsonl.r3cat && cat $NAMES > .staging/ab_keys_all.jsonl.r3cat && mv .staging/ab_keys_all.jsonl.r3cat ab_keys_all.jsonl && sha256sum ab_keys_all.jsonl && wc -l < ab_keys_all.jsonl"
  printf 'C %s\nT %s\n' "$C" "$(date -Iseconds)" > "$RAW/abkeys_cat.r3.cmd"
  if $S142 "bash -c $(printf %q "$C")" > "$RAW/abkeys_cat.r3.out" 2>&1; then
    echo "{\"item\":\"abkeys_cat\",\"status\":\"ok\",\"out\":\"$(tr '\n' ' ' < "$RAW/abkeys_cat.r3.out")\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
    echo "abkeys_cat ok: $(cat "$RAW/abkeys_cat.r3.out")"
  else
    echo "{\"item\":\"abkeys_cat\",\"status\":\"fail\",\"out\":\"$(tr '\n' ' ' < "$RAW/abkeys_cat.r3.out")\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
    echo "abkeys_cat FAILED: $(cat "$RAW/abkeys_cat.r3.out")"; exit 5
  fi
fi
echo "{\"event\":\"end_r3\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
echo DONE_P8_RELAY_R3
