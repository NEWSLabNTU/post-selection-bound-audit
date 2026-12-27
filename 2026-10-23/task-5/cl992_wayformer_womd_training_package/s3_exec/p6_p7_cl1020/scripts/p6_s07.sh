#!/usr/bin/env bash
# Seed 07 P6 from the PC, run from T5: wait for the end record (P1, every 5 min, at most 24 reads), manifest, emit on 142 (read-only), chunks, land on 241.
# Each step stops the run when its own success line is absent.
set -u -o pipefail
S3=cl992_wayformer_womd_training_package/s3_exec; D=$S3/p6_p7_cl1020; R=$D/records
PY="python -I -B -X utf8"
for n in $(seq 1 24); do
  $PY cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --timeout 200 --script $S3/line_todo_20261211/p1/DRAFT_READ_P1_WAYFORMER_WOMD07_142.sh < /dev/null > $R/P1_S07_console_$n.txt 2>&1
  date -Is; tr -d '\r' < $R/P1_S07_console_$n.txt | tail -4
  grep -q P1_TERMINAL_CKPT_VERIFIED $R/P1_S07_console_$n.txt && break
  grep -q -E "AssertionError|Traceback" $R/P1_S07_console_$n.txt && { echo "STOPPED P1 error"; exit 1; }
  [ "$n" = 24 ] && { echo "STOPPED P1 not finished"; exit 1; }
  sleep 300
done
read -r NAME SHA BYTES < <(python -I -B -X utf8 -c "
import json,re,sys
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
d=json.loads(re.search(r'P1_TERMINAL_CKPT_VERIFIED (\{.*?\})',t).group(1))
sys.stdout.write('%s %s %d\n'%(d['checkpoint'].rsplit('/',1)[1],d['sha256'],d['bytes']))" $R/P1_S07_console_$n.txt | tr -d '\r')
echo "CKPT $NAME $SHA $BYTES"
[ "$NAME" = "epoch=150-b061f5922a8744cf2.ckpt" ] || { echo "STOPPED checkpoint name differs"; exit 1; }
python -B $D/code/p6/make_p6.py manifest 20261007 $S3/dot_cl992_t1_20261208/DRAFT_womd-s20261007-v1_with_womd_application.json 6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460 7ee38a976007877a1e93434e7adb601ea9a9b4f41017785300f461e2ace65d16 "$NAME" "$SHA" "$BYTES" $D/p6_s07 || { echo "STOPPED manifest"; exit 1; }
{ sha256sum $D/p6_s07/MANIFEST.json $D/p6_s07/emit_142.sh $D/code/p6/*.py $D/scripts/p6_s07.sh; date -Is; } | tee $R/P6_S07_PRERUN_SHA.txt
$PY cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --timeout 1200 --script $D/p6_s07/emit_142.sh < /dev/null > $D/p6_s07/emit_wrapper_stdout.bin 2> $R/P6_S07_EMIT_stderr.txt
tr -d '\r' < $R/P6_S07_EMIT_stderr.txt | tail -5
L=$(ls -d cl471_wayformer_training/remote/ssh142_log/*_10.2.15.142 | sort | tail -1)
grep -q "EMITTED files=33" $L/stderr.txt && grep -q "EMIT_RC 0" $L/stderr.txt || { echo "STOPPED emit, log $L"; exit 1; }
echo "EMIT_LOG $L"
python -B $D/code/p6/make_p6.py chunks $D/p6_s07 $L/stdout.txt s07 || { echo "STOPPED chunks"; exit 1; }
{ sha256sum $D/p6_s07/to_241/*; date -Is; } >> $R/P6_S07_PRERUN_SHA.txt
for f in $(ls $D/p6_s07/to_241/append_*.sh) $D/p6_s07/to_241/finish.sh; do
  echo "== $(basename $f)"
  O=$($PY cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --timeout 1200 --script $f < /dev/null 2>&1 | grep -E "REFUSED|CHUNK|LANDED|LAND_RC|^[0-9a-f]{64}  |ssh_log|Error"); echo "$O"
  echo "$O" | grep -q "LAND_RC 0" || { echo STOPPED; exit 1; }
done 2>&1 | tee $R/P6_S07_LAND_console.txt
date -Is; echo P6_S07_DONE
