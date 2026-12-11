set -u
# r2: reads inputs_r2 (builder r2 576cde34, supersedes inputs_r1); otherwise identical to the r1 file of the same stem.
# CL829 WOMD label-free throughput: acceptance rows on the REAL measurement outputs (template; fill cbb440ba39c6f918f2e1bd1b41acbd63bd2d0f1296d8797ea183e11b6dc39cb7 with the
# inner-script digest that fill_measure.py derives from the filled s9 script, into a new file s10_verify_real_rN.sh).
# CPU only (no GPU visible), detached, after HB_DONE is in handback_gpu0_20261209.txt. Writes verify_real_gpu0_20261209.json and its log only.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
grep -q '^HB_DONE$' handback_gpu0_20261209.txt || { echo "STOP: handback not complete"; tail -5 handback_gpu0_20261209.txt; exit 0; }
for d in verify_real_gpu0_20261209.json run_verify_real_gpu0_20261209.sh logs/verify_real_gpu0_20261209.log; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
cat > run_verify_real_gpu0_20261209.sh <<'CL829_WOMD_VERIFY'
set -u
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=
echo "VERIFY_REAL_START $(date -Iseconds) pid=$$"
nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/verify_throughput_gpu0.py --mode real \
  --out real_gpu0_20261209 --inputs inputs_r2 \
  --run-config /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json \
  --run-config-sha256 efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548 \
  --handback handback_gpu0_20261209.txt --inner-sha256 b83cac45523f38c95486bf5dc20411dd676c070bc5346474312b266bd3721d47 --record verify_real_gpu0_20261209.json --negative
echo "VERIFY_REAL_EXIT $? $(date -Iseconds)"
CL829_WOMD_VERIFY
echo "RUN_VERIFY_REAL_SHA256 $(sha256sum run_verify_real_gpu0_20261209.sh | cut -d' ' -f1)"
nohup setsid bash run_verify_real_gpu0_20261209.sh > logs/verify_real_gpu0_20261209.log 2>&1 < /dev/null &
echo "VERIFY_LAUNCHED pid=$!"
sleep 5
cat logs/verify_real_gpu0_20261209.log
echo S10_END
