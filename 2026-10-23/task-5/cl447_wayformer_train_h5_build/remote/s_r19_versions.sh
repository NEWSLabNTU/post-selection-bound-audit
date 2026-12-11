# CL447 read-only: tar every code file and config under our code/ and inputs/ (code and configs only) + all BATCH_RECEIPTs, base64
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
cd /mnt/disk1/thsxw/cl447_wayformer_h5
sha256sum code/* inputs/*.json inputs/*.sha256 1>&2
tar --sort=name -czf - code inputs/*.json inputs/*.sha256 runtime/*/attempt-*/BATCH_RECEIPT.json runtime/progress.jsonl runtime/space_ledger.jsonl | base64 -w0
echo
