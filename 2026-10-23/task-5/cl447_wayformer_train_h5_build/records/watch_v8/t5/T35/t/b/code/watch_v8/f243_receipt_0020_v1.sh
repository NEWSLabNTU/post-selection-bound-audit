# CL447, note 02 A1: read-only fetch of 0020's receipt, which the unchanged state script's glob (001[0-9]) leaves out.
# Reads only this task's runtime: progress.jsonl, space_ledger.jsonl, 0020's BATCH_RECEIPT.json.  Writes no file.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
date -Iseconds 1>&2
cd /mnt/disk1/thsxw/cl447_wayformer_h5 || exit 1
set -- runtime/progress.jsonl runtime/space_ledger.jsonl
n=0
for f in runtime/train-s02-batch-0020/attempt-*/BATCH_RECEIPT.json; do
  if [ -f "$f" ]; then set -- "$@" "$f"; n=$((n+1)); fi
done
echo "receipts_0020=$n" 1>&2
tar --sort=name -czf - "$@" | base64 -w0
echo
