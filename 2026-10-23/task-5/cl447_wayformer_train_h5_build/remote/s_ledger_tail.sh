# CL447 read-only: last space-gate rows
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
tail -2 /mnt/disk1/thsxw/cl447_wayformer_h5/runtime/space_ledger.jsonl
