set -eu
umask 077
D=/home/thsxw/cl1282_mtr06_gpu0
trap 'code=$?; echo "EXIT $code $(date -Is)" > "$D/EXIT.txt"' EXIT
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "START $(date -Is) GPU0 $CUDA_VISIBLE_DEVICES"
timeout -k 5s 3590s /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B -u "$D/high82.py"
