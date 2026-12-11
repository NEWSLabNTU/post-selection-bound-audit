set -u
# r2: reads inputs_r2 (builder r2 576cde34, supersedes inputs_r1); otherwise identical to the r1 file of the same stem.
# CL829 WOMD label-free throughput, REAL measurement on 241 GPU0 (template; fill b3db45cd66a0a43535cbb6ff049e9da4008d49ca5aa683d065a77856bed5eb97 / 0b1913cd6cb1f6053b2d7d31156b1b6c4a06a09dcf2afa5ed9a61a69c06328ef from the
# accepted build into a new file s9_measure_rN.sh). Run before formal ledger
# production, or earlier empty GPU0 per the owner allocation (2026-12-09). Seed-06 epoch-40 weights. 45-minute total card budget (dispatch section 2):
# in-process stop-new at 2400 s, outer timeout -k 50 2640 (TERM at 2640 s, forced end 50 s later, both < 2700 s).
# The outer part only checks and launches; the inner script does the GPU run and the handback record. No signal to any
# process other than this measurement's own timeout; GPU1 training may continue.
nvidia-smi
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fqx 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'; then echo 'STOP: GPU0 occupied'; exit 0; fi
FREE=$(df -B1 --output=avail /home/thsxw/mtr_formal_241 | tail -1 | tr -d ' ')
echo "DF_HOME_AVAIL_BYTES=$FREE"
if [ "$FREE" -lt 53687091200 ]; then echo "STOP: /home free space below the 50 GiB margin"; exit 0; fi
for d in real_gpu0_20261209 handback_gpu0_20261209.txt measure_inner_gpu0_20261209.sh; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
[ "$(sha256sum inputs_r2/INPUT.json | cut -d' ' -f1)" = "b3db45cd66a0a43535cbb6ff049e9da4008d49ca5aa683d065a77856bed5eb97" ] || { echo "STOP: INPUT.json differs from the bound list"; exit 0; }
[ "$(sha256sum inputs_r2/SELECTION.json | cut -d' ' -f1)" = "0b1913cd6cb1f6053b2d7d31156b1b6c4a06a09dcf2afa5ed9a61a69c06328ef" ] || { echo "STOP: SELECTION.json differs"; exit 0; }
cat > measure_inner_gpu0_20261209.sh <<'CL829_WOMD_INNER'
set -u
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R"
HB="$R/handback_gpu0_20261209.txt"
echo "HB_INNER_SHA256=$(sha256sum measure_inner_gpu0_20261209.sh | cut -d' ' -f1)" > "$HB"
echo "HB_START_EPOCH=$(date +%s.%N)" >> "$HB"
echo "HB_START_UTC=$(date -u -Iseconds)" >> "$HB"
echo "HB_SID=$$" >> "$HB"
if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fqx 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'; then echo 'HB_GPU0_OCCUPIED_AT_LAUNCH=yes' >> "$HB"; echo 'STOP: GPU0 occupied'; exit 0; fi
echo "HB_GPU0_OCCUPIED_AT_LAUNCH=no" >> "$HB"
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits | sed 's/^/HB_GPU_BEFORE /' >> "$HB"
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits | sed 's/^/HB_APP_BEFORE /' >> "$HB"
uptime | sed 's/^/HB_LOAD_BEFORE /' >> "$HB"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f \
  PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
timeout -k 50 2640 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/womd_throughput_gpu0.py --mode real \
  --run-config /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json \
  --run-config-sha256 efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548 \
  --entry-dir /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo --out real_gpu0_20261209 --epoch 40 --device cuda:0 \
  --input inputs_r2/INPUT.json --input-sha256 b3db45cd66a0a43535cbb6ff049e9da4008d49ca5aa683d065a77856bed5eb97 --selection inputs_r2/SELECTION.json --selection-sha256 0b1913cd6cb1f6053b2d7d31156b1b6c4a06a09dcf2afa5ed9a61a69c06328ef
RC=$?
echo "HB_EXIT=$RC" >> "$HB"
echo "HB_END_EPOCH=$(date +%s.%N)" >> "$HB"
echo "HB_END_UTC=$(date -u -Iseconds)" >> "$HB"
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits | tr -d ' ' | tr ',' ' ' | \
  while read -r pid uuid mem; do
    sid=$(ps -o sid= -p "$pid" 2>/dev/null | tr -d ' ')
    ours=no; [ "$sid" = "$$" ] && ours=yes
    echo "HB_APP $pid $uuid $mem $ours" >> "$HB"
  done
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits | sed 's/^/HB_GPU_AFTER /' >> "$HB"
uptime | sed 's/^/HB_LOAD_AFTER /' >> "$HB"
echo "HB_DONE" >> "$HB"
CL829_WOMD_INNER
echo "INNER_SHA256 $(sha256sum measure_inner_gpu0_20261209.sh | cut -d' ' -f1)"
nohup setsid bash measure_inner_gpu0_20261209.sh > logs/measure_gpu0_20261209.log 2>&1 < /dev/null &
echo "MEASURE_LAUNCHED pid=$!"
sleep 20
cat handback_gpu0_20261209.txt
tail -5 logs/measure_gpu0_20261209.log
echo S9_END
