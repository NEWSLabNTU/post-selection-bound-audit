#!/usr/bin/env bash
# CL464: resumable, chunked, compressed stream of batch 0001 from 243 (read-only, nice 19 / ionice c2 n7) via this machine
# (no local disk) into 142:/tmp3/thsxw_wf/data/<product>/. Ledger of finished chunks = resume point.
# usage: bash xfer_batch.sh PRODUCT SIZE EXPECTED_MANIFEST_SHA256 [LEVEL]
export MSYS_NO_PATHCONV=1
PRODUCT=$1; SIZE=$2; EXP_MANIFEST=$3; LEVEL=${4:-3}
HERE=$(cd "$(dirname "$0")" && pwd)
RAW="$HERE/../raw/xfer/$PRODUCT"
mkdir -p "$RAW"
LEDGER="$RAW/ledger.jsonl"; touch "$LEDGER"
K="$HERE/known_hosts_142"
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=4"
S243="ssh $O thsxw@10.4.42.243"
S142="ssh $O -o UserKnownHostsFile=$K -o PasswordAuthentication=no thsxw@10.2.15.142"
SRC=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/$PRODUCT
DST=/tmp3/thsxw_wf/data/$PRODUCT
X=/tmp3/thsxw_wf/xfer/$PRODUCT
BS=4194304; PER=256; CHUNK=$((BS*PER))
N=$(( (SIZE + CHUNK - 1) / CHUNK ))
if [ "$LEVEL" = none ]; then COMP="cat"; DECOMP="cat"; else COMP="nice -n 19 zstd -T4 -$LEVEL -q -c"; DECOMP="zstd -d -q -c"; fi

$S142 "nvidia-smi -L >/dev/null; mkdir -p $DST $X/chunks && ls -la $DST | head" || exit 1
echo "{\"event\":\"start\",\"t\":\"$(date -Iseconds)\",\"level\":\"$LEVEL\",\"chunks\":$N,\"chunk_bytes\":$CHUNK}" >> "$LEDGER"

for ((i=0; i<N; i++)); do
  if grep -q "\"chunk\":$i,\"status\":\"ok\"" "$LEDGER"; then continue; fi
  for attempt in 1 2 3 4 5; do
    s=$(date +%s.%N)
    A="nice -n 19 ionice -c2 -n7 dd if=$SRC/0.h5 bs=$BS skip=$((i*PER)) count=$PER iflag=fullblock status=none | tee >(sha256sum | cut -c1-64 >&2) | $COMP; wait"
    B="tee >(wc -c > $X/chunks/$i.cbytes) | $DECOMP | tee >(sha256sum | cut -c1-64 > $X/chunks/$i.dst_sha) | dd of=$DST/0.h5 bs=$BS seek=$((i*PER)) conv=notrunc status=none; r=\${PIPESTATUS[*]}; sleep 2; echo \$(cat $X/chunks/$i.cbytes) \$(cat $X/chunks/$i.dst_sha) \$r"
    $S243 "bash -c $(printf %q "$A")" 2> "$RAW/c$i.src_sha" | $S142 "bash -c $(printf %q "$B")" > "$RAW/c$i.dst"
    rc=("${PIPESTATUS[@]}")
    e=$(date +%s.%N)
    src=$(tr -d '\r\n ' < "$RAW/c$i.src_sha" | grep -oE '[0-9a-f]{64}' | head -1)
    read -r cb dst rrc < "$RAW/c$i.dst"
    raw=$(( i == N-1 ? SIZE - i*CHUNK : CHUNK ))
    secs=$(awk -v a=$s -v b=$e 'BEGIN{printf "%.2f", b-a}')
    if [ "${rc[0]}" = 0 ] && [ "${rc[1]}" = 0 ] && [ -n "$src" ] && [ "$src" = "$dst" ]; then
      echo "{\"chunk\":$i,\"status\":\"ok\",\"attempt\":$attempt,\"raw\":$raw,\"cbytes\":$cb,\"secs\":$secs,\"sha\":\"$src\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "chunk $i/$N ok raw=$raw c=$cb ${secs}s"
      break
    else
      echo "{\"chunk\":$i,\"status\":\"fail\",\"attempt\":$attempt,\"rc\":\"${rc[*]}\",\"src\":\"$src\",\"dst\":\"$dst\",\"secs\":$secs,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
      echo "chunk $i attempt $attempt FAILED rc=${rc[*]} src=$src dst=$dst"
      sleep 20
    fi
  done
  grep -q "\"chunk\":$i,\"status\":\"ok\"" "$LEDGER" || { echo "GIVING UP at chunk $i"; echo "{\"event\":\"giveup\",\"chunk\":$i,\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"; exit 3; }
done
# small files of the product (checked against the receipt where it has digests, else against 243-side sha)
s=$(date +%s)
$S243 "cd $SRC && nice -n 19 ionice -c2 -n7 tar -cf - --exclude=0.h5 ." | $S142 "tar -C $DST -xf - && echo smallfiles_ok"
echo "{\"event\":\"smallfiles\",\"rc\":\"${PIPESTATUS[*]}\",\"secs\":$(( $(date +%s)-s )),\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
echo "{\"event\":\"end\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"
echo DONE_TRANSFER
# verify on 142 against the receipt: CL447 manifest over the whole product dir (includes 0.h5 bytes)
$S142 "/home/thsxw/cl464/venv310/bin/python -B /tmp3/thsxw_wf/tools/manifest142.py $DST" > "$RAW/manifest_142.json"
got=$(grep -oE '"manifest_sha256": "[0-9a-f]{64}"' "$RAW/manifest_142.json" | grep -oE '[0-9a-f]{64}')
if [ "$got" = "$EXP_MANIFEST" ]; then echo "MANIFEST_MATCH $got"; echo "{\"event\":\"manifest\",\"match\":true,\"sha\":\"$got\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER";
else echo "MANIFEST_MISMATCH got=$got exp=$EXP_MANIFEST"; echo "{\"event\":\"manifest\",\"match\":false,\"got\":\"$got\",\"exp\":\"$EXP_MANIFEST\",\"t\":\"$(date -Iseconds)\"}" >> "$LEDGER"; exit 4; fi
