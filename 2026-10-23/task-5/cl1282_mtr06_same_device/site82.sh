set -eu
date -Is
hostname
nvidia-smi --query-gpu=index,uuid,driver_version,name,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
cd /home/thsxw/mtr_formal_241/throughput06_20261206
df -B1 --output=avail .
for p in /home/thsxw/cl870_mtr_5090_short/venv/bin/python code/derived/womd_production_s06.py code/derived/womd_throughput_gpu0.py production_s06_gpu0_20261209/formal/RUN_IDENTITY.json production_s06_joined_20261212/certificate/RUN_IDENTITY.json inputs_full_s06_20261209/BUILD_RECEIPT.json /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json '/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0016/checkpoints/epoch=040-bc48603ed12b14ec1.ckpt'; do
 if test -f "$p"; then sha256sum "$p"; else echo ABSENT "$p"; fi
done
for p in production_s06_gpu0_20261209/formal/w production_s06_joined_20261212/certificate/w inputs_full_s06_20261209; do stat -c '%F %n' "$p" || exit 2; done
date -Is
