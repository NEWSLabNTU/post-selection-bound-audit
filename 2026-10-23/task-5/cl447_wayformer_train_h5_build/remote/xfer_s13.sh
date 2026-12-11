#!/usr/bin/env bash
# CL447 supplement 13A item 1: relay from 142 through this machine (nothing kept on the local disk) to 241.
#   inputs    : the 1,456 files of the SHA-verified batch 0001 mirror, by list
#   reference : the five files the frozen comparison reads, from 142's data directory (hashed against the PASS receipt first)
# Reads nothing from 243.  Everything is re-hashed on 241 afterwards.  A failed stream stops; nothing is retried here.
# usage: bash xfer_s13.sh inputs|reference
export MSYS_NO_PATHCONV=1
set -u
WHAT=$1
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
OUT=$B/raw/s13/xfer_$WHAT
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 4; }
mkdir -p "$OUT"
R=/tmp3/thsxw_wf/cl447_b142
T=/mnt/evo/thsxw/cl447_s13
NAME=train-s02-batch-0001-wayformer-full-a2
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=8"
H142="-o UserKnownHostsFile=$B/remote/known_hosts_142 -o PasswordAuthentication=no"
Z="nice -n 19 zstd -T4 -3 -q -c"
case $WHAT in
  inputs)
    L=$(gzip -n -c < "$B/raw/s13/relay_list.txt" | base64 -w0)
    A="set -o pipefail; nvidia-smi -L >&2; cd $R/mnt_disk1 && echo $L | base64 -d | gzip -d | nice -n 19 tar -T - -cf - | $Z"
    DEST=$T/mnt_disk1 ;;
  reference)
    A="set -o pipefail; nvidia-smi -L >&2; cd /tmp3/thsxw_wf/data/$NAME && nice -n 19 tar -cf - 0.h5 file_list.pkl provenance.jsonl full_sample.json identities.json | $Z"
    DEST=$T/reference/$NAME ;;
  *) echo "bad argument"; exit 4 ;;
esac
C="set -o pipefail; nvidia-smi -L >&2; zstd -d -q -c | nice -n 19 tar -C $DEST --no-same-owner --keep-old-files -xf -"
printf '%s\n' "142: ${A:0:400}" "241: $C" > "$OUT/request.txt"
date -Iseconds > "$OUT/start"
ssh $O $H142 thsxw@10.2.15.142 "bash -c $(printf %q "$A")" 2> "$OUT/src.stderr" \
  | tee >(wc -c > "$OUT/compressed_bytes") \
  | ssh $O thsxw@10.4.42.241 "bash -c $(printf %q "$C")" 2> "$OUT/dst.stderr"
echo "${PIPESTATUS[*]}" > "$OUT/rc"
date -Iseconds > "$OUT/end"
echo "$WHAT rc=$(cat "$OUT/rc") start=$(cat "$OUT/start") end=$(cat "$OUT/end")"
[ "$(cat "$OUT/rc")" = "0 0 0" ] || { tail -3 "$OUT/src.stderr" "$OUT/dst.stderr"; exit 2; }
