# Rehearsal of s3_step2_241.sh on stand-ins (own tooling).  A sed copy of the runner with stand-in paths, NICE empty,
# stand-in digests and counts; the reconversion is a stub (copy + prefix rewrite), so P3 is expected to FAIL on the
# output_bytes and raw_identity_sha256 items only.  usage: bash reh_runner.sh CASE   (CASE = R1 | R2 | R3 | R4)
set -u
R=C:/Users/12254/AppData/Local/Temp/claude/s/709828158736/scratchpad/step2_reh
T5=D:/Codex/2026-10-23/task-5
SC=$T5/cl992_wayformer_womd_training_package/s3_exec/phase_b/scripts
CASE=$1
B=$R/$CASE
test ! -e $B || { echo "case dir exists: $B"; exit 9; }
mkdir -p $B
python -I -B $R/mk_standins.py $B > $B/standins.txt
cat $B/standins.txt
RLS=$(awk '{print $4}' $B/standins.txt)
SLS=$(awk '{print $6}' $B/standins.txt)
WT=$B/wt
S3=$WT/cl992_s3
mkdir -p $S3/code
cp $SC/s3checks_r2.py $SC/s3_meta_241.py $B/TRAIN_SHARDS_v1.txt $B/final_aggregate.json $S3/code/
cat > $S3/code/s3_reconvert_00008.sh <<EOF
set -u
test ! -e $S3/reconvert/00008 || exit 6
mkdir -p $S3/reconvert $S3/reconvert_logs/00008
cp -r $WT/converted_v2/00008 $S3/reconvert/00008
sed -i "s#$WT/converted_v2#$S3/reconvert#g" $S3/reconvert/00008/raw_identity.jsonl
echo '[]' > $S3/reconvert_logs/00008/conversion_guard.json
printf '{"PYTHONHASHSEED":"0","CUDA_VISIBLE_DEVICES":"","PYTHONPATH":"","interpreter":"python","tool_sha256":"baeb535b7203417db6a9a599c64b490b99cf1f0c929541e307a8e94c497209b6","exit_code":0}\n' > $S3/reconvert_logs/00008/receipt.json
echo STUB_RECONVERT_DONE
EOF
sed -e "s#^S3=.*#S3=$S3#" -e "s#^WT=.*#WT=$WT#" -e "s#^PY=.*#PY=python#" -e 's#^NICE=.*#NICE=#' \
    -e "s#^SL_SHA=.*#SL_SHA=$SLS#" -e "s#^RL_SHA=.*#RL_SHA=$RLS#" -e 's#^NSHARDS=.*#NSHARDS=2#' -e 's#^NSCENES=.*#NSCENES=2#' \
    $SC/s3_step2_241.sh > $S3/code/s3_step2_241.sh
diff $SC/s3_step2_241.sh $S3/code/s3_step2_241.sh > $B/runner_sed.diff
echo "sed diff lines: $(grep -c '^[<>]' $B/runner_sed.diff)"
case $CASE in
  R2) printf 'x' >> $WT/raw/training/training.tfrecord-00020-of-01000 ;;
  R3) mkdir $WT/converted_v2/extra_dir ;;
esac
if [ $CASE = R4 ]; then
  python -I -B $S3/code/s3_meta_241.py $WT/cl211_logs $B/before.txt
  printf 'new' > $WT/cl211_logs/added.txt
  python -I -B $S3/code/s3_meta_241.py $WT/cl211_logs $B/after.txt
  python -I -B $S3/code/s3checks_r2.py metadiff --row P11_R4 --before $B/before.txt --after $B/after.txt
  echo "R4 metadiff rc=$?"
  exit 0
fi
bash $S3/code/s3_step2_241.sh > $B/runner.out 2>&1
echo "runner exit=$?"
cat $S3/logs/runner.log
echo "== STEP2_DONE.json"; cat $S3/STEP2_DONE.json
echo "== P1_RESULT.json"; cat $S3/p1/P1_RESULT.json 2>&1
echo "== receipts"; ls $S3/receipts
echo "== manifest"; ls $S3/manifests 2>&1; head -3 $S3/manifests/converted_v2.sha256 2>&1
echo "== meta before cl211_logs"; cat $S3/meta/before_cl211_logs.txt 2>&1
echo "== receipt meta_before_cl211_logs"; cat $S3/receipts/meta_before_cl211_logs.txt 2>&1
echo "== P3 receipt"; cat $S3/receipts/P3.txt 2>&1 | grep -v ' OK$'
echo "== P11 receipts"; tail -1 $S3/receipts/P11_*.txt 2>&1
echo "== runner.out"; cat $B/runner.out
