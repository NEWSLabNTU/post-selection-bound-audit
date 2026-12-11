#!/usr/bin/env bash
# CL447 supplement 11: relay one batch's closed train-only input set 243 -> this machine (no local disk) -> 142.
# Each file is SHA-checked against its binding on 243 while read, and all files are re-hashed on 142 afterwards.
# usage: bash xfer_src_s11.sh <batch short id, e.g. 0001> <attempt whose WRITE plan is used>
export MSYS_NO_PATHCONV=1
set -u
ID=$1; ATT=$2
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
OUT=$B/raw/s11/xfer_$ID
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 4; }
mkdir -p "$OUT"
PLAN=/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-$ID/attempt-$ATT/plan_write.json
R=/tmp3/thsxw_wf/cl447_b142
O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o ServerAliveInterval=15 -o ServerAliveCountMax=8"
H142="-o UserKnownHostsFile=$B/remote/known_hosts_142 -o PasswordAuthentication=no"
P64=$(base64 -w0 < "$B/code/s11/pack_243.py")
A="set -o pipefail; nvidia-smi -L >&2; nice -n 19 ionice -c2 -n7 python3 -B -c 'import base64;exec(base64.b64decode(\"$P64\").decode())' $PLAN | nice -n 19 zstd -T2 -3 -q -c"
C="set -o pipefail; nvidia-smi -L >&2; tee >(wc -c > $R/runs/xfer_$ID.cbytes) | zstd -d -q -c | nice -n 19 tar -C $R/mnt_disk1 --no-same-owner --skip-old-files -xf -"
printf '%s\n' "243: $A" "142: $C" > "$OUT/request.txt"
date -Iseconds > "$OUT/start"
ssh $O thsxw@10.4.42.243 "bash -c $(printf %q "$A")" 2> "$OUT/src.stderr" | ssh $O $H142 thsxw@10.2.15.142 "bash -c $(printf %q "$C")" 2> "$OUT/dst.stderr"
echo "${PIPESTATUS[*]}" > "$OUT/rc"
date -Iseconds > "$OUT/end"
grep -q '^PACK_DONE' "$OUT/src.stderr" || { echo "pack incomplete rc=$(cat "$OUT/rc")"; tail -3 "$OUT/src.stderr"; exit 2; }
[ "$(cat "$OUT/rc")" = "0 0" ] || { echo "stream failed rc=$(cat "$OUT/rc")"; exit 2; }
grep '^SHA ' "$OUT/src.stderr" | tr -d '\r' | awk '{print $2"  "$3}' > "$OUT/inputs.sha256"
ssh $O $H142 thsxw@10.2.15.142 "nvidia-smi -L >/dev/null; cd $R/mnt_disk1 && cat > $R/runs/inputs_$ID.sha256 && nice -n 19 sha256sum -c --quiet $R/runs/inputs_$ID.sha256; echo VERIFY_RC=\$?; wc -l < $R/runs/inputs_$ID.sha256; cat $R/runs/xfer_$ID.cbytes" < "$OUT/inputs.sha256" > "$OUT/verify142.txt" 2>&1
date -Iseconds > "$OUT/verified"
cat "$OUT/rc" "$OUT/start" "$OUT/end" "$OUT/verified" "$OUT/verify142.txt"
