set -u
# r2: reads inputs_r2 (builder r2 576cde34, supersedes inputs_r1); otherwise identical to the r1 file of the same stem.
# CL829 WOMD label-free throughput prep, step 2: CPU-only dry checks on 241 (no GPU visible to the processes).
# (a) format-check: route model build + strict load of the latest completed a0010 checkpoint with its NAS receipt;
# (b) synthetic: C05 stand-in decoder on the built inputs, scaled segments; (c) acceptance rows on both, with negatives.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
df -h /home/thsxw/mtr_formal_241
tail -3 logs/build_r2.log
grep -q '^BUILD_EXIT 0 ' logs/build_r2.log || { echo "STOP: input build not finished with exit 0"; exit 0; }
test -f inputs_r2/BUILD_RECEIPT.json || { echo "STOP: build receipt absent"; exit 0; }
for d in dry_format_r1 dry_synth_r1 verify_format_r1.json verify_synth_r1.json; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
cat > run_dry_r1.sh <<'CL829_WOMD_DRY'
set -u
cd /home/thsxw/mtr_formal_241/throughput06_20261206
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
CFG=/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10/MTR_WOMD_S20261006_NAS.json
CFGSHA=4b6ce37aaded1449e9021c867f1d333578436b9a0ae3c4f3a074b73e5f347e68
ENTRY=/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10/entry_evo
export CUDA_VISIBLE_DEVICES=
ISHA=$(sha256sum inputs_r2/INPUT.json | cut -d' ' -f1)
SSHA=$(sha256sum inputs_r2/SELECTION.json | cut -d' ' -f1)
echo "DRY_START $(date -Iseconds) pid=$$ input=$ISHA selection=$SSHA"
nice -n 19 ionice -c 3 $PY -B code/derived/womd_throughput.py --mode format-check --run-config $CFG --run-config-sha256 $CFGSHA \
  --entry-dir $ENTRY --out dry_format_r1 --epoch 0
echo "DRY_FORMAT_EXIT $? $(date -Iseconds)"
nice -n 19 ionice -c 3 $PY -B code/derived/womd_throughput.py --mode synthetic --run-config $CFG --run-config-sha256 $CFGSHA \
  --entry-dir $ENTRY --out dry_synth_r1 --epoch 0 --input inputs_r2/INPUT.json --input-sha256 $ISHA \
  --selection inputs_r2/SELECTION.json --selection-sha256 $SSHA --budget-seconds 300 --stop-new-at 240 \
  --segments formal=40,certificate=40,n1=20,n1b=20,n2=20
echo "DRY_SYNTH_EXIT $? $(date -Iseconds)"
if [ -f dry_format_r1/FORMAT_CHECK.json ]; then
  nice -n 19 ionice -c 3 $PY -B code/derived/verify_throughput.py --mode format-check --out dry_format_r1 \
    --run-config $CFG --run-config-sha256 $CFGSHA --record verify_format_r1.json --negative
  echo "VERIFY_FORMAT_EXIT $? $(date -Iseconds)"
fi
if [ -f dry_synth_r1/THROUGHPUT.json ]; then
  nice -n 19 ionice -c 3 $PY -B code/derived/verify_throughput.py --mode synthetic --out dry_synth_r1 --inputs inputs_r2 \
    --run-config $CFG --run-config-sha256 $CFGSHA --record verify_synth_r1.json --negative
  echo "VERIFY_SYNTH_EXIT $? $(date -Iseconds)"
fi
echo "DRY_END $(date -Iseconds)"
CL829_WOMD_DRY
echo "RUN_DRY_SHA256 $(sha256sum run_dry_r1.sh | cut -d' ' -f1)"
nohup setsid bash run_dry_r1.sh > logs/dry_r1.log 2>&1 < /dev/null &
echo "DRY_LAUNCHED pid=$!"
sleep 5
cat logs/dry_r1.log
echo S2_END
