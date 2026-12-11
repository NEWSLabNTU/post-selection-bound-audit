#!/bin/bash
# Local helper (Git Bash): upload one mini DB shard to 48329 in parallel pieces, because a single scp stream runs at about 0.1 MB/s.
# usage: upload_db_chunks.sh <db file name> <pieces>
# Pieces are byte ranges of the unchanged local file (split -n); they are concatenated on 48329 under item4/in/upload_tmp/ and only
# reported as complete when the SHA256 of the concatenation equals the SHA256 of the local source file.
L="C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/autobot_prep_v1"
SRC="D:/Wayformer-Nuplan-dataset/nuplan-v1.1/mini"; D=root@connect.bjb1.seetacloud.com; R=/root/autodl-tmp/autobot_prep_v1/item4/in/upload_tmp
f="$1"; n="$2"; W="$L/relay/item4/chunks/$f"; LOG="$L/relay/item4/chunk_upload_$f.log"
mkdir -p "$W"; echo "$(date +%FT%T) start $f pieces=$n pid=$$" >> "$LOG"
ssh -p 48329 -o BatchMode=yes $D "[ \"\$(hostname)\" = autodl-container-cf62499659-e84c6e05 ] || exit 97; mkdir -p $R/$f.parts" || { echo "mkdir failed" >> "$LOG"; exit 1; }
[ -e "$W/part_00" ] || split -n "$n" -d -a 2 "$SRC/$f" "$W/part_"
for p in "$W"/part_*; do
  ( for try in 1 2 3; do scp -q -P 48329 -o BatchMode=yes "$p" "$D:$R/$f.parts/" && { echo "$(date +%FT%T) ok $(basename $p)" >> "$LOG"; break; } || echo "$(date +%FT%T) retry $try $(basename $p)" >> "$LOG"; done ) &
done
wait
want=$(grep " $f\$" "$L/relay/item4/local_db_sha256.txt" | cut -c1-64)
got=$(ssh -p 48329 -o BatchMode=yes $D "[ \"\$(hostname)\" = autodl-container-cf62499659-e84c6e05 ] || exit 97; cd $R && cat $f.parts/part_* > $f && sha256sum $f | cut -c1-64")
echo "$(date +%FT%T) want $want got $got" >> "$LOG"
[ "$want" = "$got" ] && echo "$(date +%FT%T) CHUNKED_UPLOAD_SHA_OK $f" >> "$LOG" || echo "$(date +%FT%T) CHUNKED_UPLOAD_SHA_MISMATCH $f" >> "$LOG"
