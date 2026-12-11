set -u
# r2: reads inputs_r2 (builder r2 576cde34, supersedes inputs_r1); otherwise identical to the r1 file of the same stem.
# CL829 WOMD label-free throughput: acceptance rows on the REAL measurement outputs (template; fill __INNER_SHA__ with the
# inner-script digest that fill_measure.py derives from the filled s9 script, into a new file s10_verify_real_rN.sh).
# CPU only (no GPU visible), detached, after HB_DONE is in handback_r1.txt. Writes verify_real_r1.json and its log only.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
grep -q '^HB_DONE$' handback_r1.txt || { echo "STOP: handback not complete"; tail -5 handback_r1.txt; exit 0; }
for d in verify_real_r1.json run_verify_real_r1.sh logs/verify_real_r1.log; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
cat > run_verify_real_r1.sh <<'CL829_WOMD_VERIFY'
set -u
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=
echo "VERIFY_REAL_START $(date -Iseconds) pid=$$"
nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/verify_throughput.py --mode real \
  --out real_r1 --inputs inputs_r2 \
  --run-config /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10/MTR_WOMD_S20261006_NAS.json \
  --run-config-sha256 4b6ce37aaded1449e9021c867f1d333578436b9a0ae3c4f3a074b73e5f347e68 \
  --handback handback_r1.txt --inner-sha256 __INNER_SHA__ --record verify_real_r1.json --negative
echo "VERIFY_REAL_EXIT $? $(date -Iseconds)"
CL829_WOMD_VERIFY
echo "RUN_VERIFY_REAL_SHA256 $(sha256sum run_verify_real_r1.sh | cut -d' ' -f1)"
nohup setsid bash run_verify_real_r1.sh > logs/verify_real_r1.log 2>&1 < /dev/null &
echo "VERIFY_LAUNCHED pid=$!"
sleep 5
cat logs/verify_real_r1.log
echo S10_END
