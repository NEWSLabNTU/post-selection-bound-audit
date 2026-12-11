set -u
# CL992-S3 phase B step 3 on 142, after s3_relay_r3.sh: P4 per shard and X2 (plan r2 rows P4 and X2; plan r3 order item 4).
# P4: the relayed P2m manifest (womd_v1/manifests/converted_v2.sha256) must have digest 7c0bddd1...; it is split by shard
# prefix into receipts/P4/manifests/<shard>.sha256 (prefix removed), every manifest line must fall to a listed shard, and
# s3checks_r2.py manifest --row P4 (deploy 1, 2bd635a0...) checks each shard's files against its part; output
# receipts/P4/<shard>.txt, whose last line RESULT P4 PASS the writer requires.  A shard with a PASS receipt is skipped; a
# receipt without PASS stops the run.  X2, only when all 100 pass: chmod -R a-w womd_v1/converted, then s3checks_r2.py
# pinned -> receipts/X2.txt.  G1: the gate reader runs first; while a CL807 cpu-shard runs, nothing is written (exit 9).
# Writes only under /tmp3/thsxw_wf/womd_v1 (receipts/, logs/step3_tmp, the mode bits of converted/).  No here-documents.
export LC_ALL=C
W=${S3_W:-/tmp3/thsxw_wf/womd_v1}
PY=${S3_PY:-/home/thsxw/cl464/venv310/bin/python}
PROC=${S3_PROC:-/proc}
NICE=${S3_NICE-nice -n 19 ionice -c2 -n7}
CK=$W/code/s3checks_r2.py
TH=$W/code/s3_throttle_r3.py
M=$W/manifests/converted_v2.sha256
D=$W/converted
P=$W/receipts/P4
MSHA=${S3_MSHA:-7c0bddd130f243be706cdc9172eba50e09a52756ae072f4bd3c120517987765d}
NS=${S3_NSHARDS:-100}
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "ROOTS W=$W PY=$PY PROC=$PROC"
G=$($PY -I -B "$TH" gate --proc "$PROC" 2>&1); echo "$G"
case "$G" in *'"running": false'*) ;; *'"running": true'*) echo GATE_HOLD; exit 9;; *) echo GATE_ERROR; exit 10;; esac
echo "== code digests (deploy 1: s3checks_r2 2bd635a0..., TRAIN_SHARDS_v1 1965287e...)"; sha256sum "$CK" "$W/code/TRAIN_SHARDS_v1.txt"
echo "== df -B1 /tmp3"; df -B1 "${S3_DFPATH:-/tmp3}"
got=$(sha256sum "$M" | cut -c1-64)
echo "MANIFEST $M sha256=$got lines=$(wc -l < "$M")"
[ "$got" = "$MSHA" ] || { echo "STOP manifest digest differs from $MSHA"; exit 5; }
mkdir -p "$W/logs/step3_tmp" "$P/manifests"; export TMPDIR=$W/logs/step3_tmp
sum=0; npass=0; nfail=0
for s in $(grep -v '^#' "$W/code/TRAIN_SHARDS_v1.txt" | tr -d '\r'); do
  n=$(grep -c "^[0-9a-f]\{64\}  $s/" "$M")
  sum=$((sum + n))
  if [ -f "$P/$s.txt" ]; then
    if [ "$(grep -v '^[[:space:]]*$' "$P/$s.txt" | tail -1)" = "RESULT P4 PASS" ]; then echo "P4 $s already PASS lines=$n"; npass=$((npass + 1)); continue; fi
    echo "STOP P4 $s: receipt exists without RESULT P4 PASS"; exit 6
  fi
  if [ ! -d "$D/$s" ]; then echo "STOP P4 $s: $D/$s absent (relay not finished?)"; exit 7; fi
  [ -e "$P/manifests/$s.sha256" ] && { echo "STOP P4 $s: part manifest exists without a receipt"; exit 6; }
  grep "^[0-9a-f]\{64\}  $s/" "$M" | sed "s|^\([0-9a-f]\{64\}\)  $s/|\1  |" > "$P/manifests/$s.sha256"
  psha=$(sha256sum "$P/manifests/$s.sha256" | cut -c1-64)
  $NICE "$PY" -I -B "$CK" manifest --row P4 --manifest "$P/manifests/$s.sha256" --root "$D/$s" --manifest-sha "$psha" > "$P/$s.txt" 2>&1
  rc=$?
  last=$(grep -v '^[[:space:]]*$' "$P/$s.txt" | tail -1)
  echo "P4 $s lines=$n part_sha=$psha rc=$rc last=$last"
  if [ "$last" = "RESULT P4 PASS" ]; then npass=$((npass + 1)); else nfail=$((nfail + 1)); fi
done
total=$(wc -l < "$M")
echo "P4_SUMMARY shards_pass=$npass shards_fail=$nfail manifest_lines=$total lines_in_listed_shards=$sum"
[ "$sum" = "$total" ] || { echo "STOP manifest lines outside the listed shards: $((total - sum))"; exit 8; }
[ "$nfail" = 0 ] && [ "$npass" = "$NS" ] || { echo "STOP P4 not all pass"; exit 8; }
echo "== X2"
chmod -R a-w "$D"; echo "chmod_rc=$?"
if [ -e "$W/receipts/X2.txt" ]; then echo "X2 receipt exists:"; cat "$W/receipts/X2.txt"; else
  "$PY" -I -B "$CK" pinned --root "$D" > "$W/receipts/X2.txt" 2>&1; echo "X2 rc=$?"; cat "$W/receipts/X2.txt"; fi
echo "== receipts"; ls -la "$W/receipts" | head -5; ls "$P" | wc -l
echo "CLOCK_END $(date '+%F %T %z')"
