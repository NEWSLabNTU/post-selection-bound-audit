# CL447 read-only: tar receipts, plans, space ledger, progress, xcheck/verification/gate reports (small files) as base64
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
cd /mnt/disk1/thsxw/cl447_wayformer_h5
tar --sort=name -czf - runtime/progress.jsonl runtime/space_ledger.jsonl runtime/LANES \
  runtime/gate-train-s02-batch-0001 runtime/train-s02-batch-0001 \
  h5/gate-train-s02-batch-0001-wayformer-sample-a2/gate_report.json h5/gate-train-s02-batch-0001-wayformer-sample-a2/checker.stdout.json \
  h5/gate-train-s02-batch-0001-wayformer-sample-a2/supervisor_receipt.json \
  h5/train-s02-batch-0001-wayformer-full-a2/gate_report.json h5/train-s02-batch-0001-wayformer-full-a2/verification.json \
  h5/train-s02-batch-0001-wayformer-full-a2/supervisor_receipt.json h5/train-s02-batch-0001-wayformer-full-a2/supervisor_receipt_expect.json \
  h5/train-s02-batch-0001-wayformer-full-a2/supervisor_receipt_verify.json h5/train-s02-batch-0001-wayformer-full-a2/writer_identity.json \
  h5/train-s02-batch-0001-wayformer-full/gate_report.json h5/train-s02-batch-0001-wayformer-full/supervisor_receipt_verify.json \
  inputs/*.json inputs/*.sha256 2>/dev/null | base64 -w0
echo
