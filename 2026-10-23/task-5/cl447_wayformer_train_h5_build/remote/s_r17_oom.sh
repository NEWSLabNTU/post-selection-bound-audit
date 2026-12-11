# CL447 read-only: kernel/journal messages around 09:48 (OOM?), 0011 receipt
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
dmesg -T 2>&1 | grep -i -E "oom|Killed proc|out of memory" | tail -15
journalctl -k --since "2026-11-22 09:40" --until "2026-11-22 09:55" --no-pager 2>&1 | grep -i -E "oom|Killed|memory" | tail -15
journalctl --user --since "2026-11-22 09:45" --until "2026-11-22 09:52" --no-pager 2>&1 | grep -i "h5-train-s02-batch-0011" | tail -10
python3 -c "
import json; b=json.load(open('/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0011/attempt-1/BATCH_RECEIPT.json'))
print(b['failure']); [print(s['step'], s.get('returncode',''), json.dumps(s.get('result',{}))[:600], (s.get('stderr_tail') or '')[-300:]) for s in b['steps']]"
