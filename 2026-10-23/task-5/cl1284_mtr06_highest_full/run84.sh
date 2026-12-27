set -eu
umask 077
D=/home/thsxw/cl1284_mtr06_gpu0
trap 'code=$?; echo "EXIT $code $(date -Is)" > "$D/EXIT.txt"' EXIT
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "START $(date -Is) GPU0 $CUDA_VISIBLE_DEVICES"
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
I="$PWD/inputs_full_s06_20261209"
"$PY" -B -u "$D/produce84.py" formal "$I" "$D"
echo "F_END $(date -Is)"
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 "$PY" -B -u "$D/produce84.py" verify_formal "$I" "$D"
sha256sum "$D/formal/"{RUN_IDENTITY.json,HEADER.json,LEDGER.jsonl,READBACK.json}
echo "F_VERIFIED $(date -Is)"
