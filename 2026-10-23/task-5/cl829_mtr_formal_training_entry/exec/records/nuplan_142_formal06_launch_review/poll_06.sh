set -eu
python3 -I -S -B - <<'PY'
import json,time
from pathlib import Path
c=Path('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006')
terminal=c/'runner-cl829-mtr-nuplan-s20261006-a0001/terminal.json'
requests=c/'requests'
acks=c/'acks'
for i in range(13):
    if not requests.is_dir() or not acks.is_dir(): raise RuntimeError('Formal receipt directories absent')
    pending=[]
    for marker in sorted(requests.glob('*.ckpt.archive_request.json.ready')):
        source=marker.with_suffix('')
        ack=acks/(source.name[:-len('.archive_request.json')]+'.archive_ack.json')
        if not ack.exists():
            pending.append((str(source),json.loads(marker.read_bytes())['request_sha256']))
    ended=json.loads(terminal.read_bytes()) if terminal.exists() else None
    if pending or ended is not None or i==12: break
    time.sleep(5)
print('SERVICE '+json.dumps(dict(pending=pending,terminal=ended,ack_count=len(list(acks.glob('*.archive_ack.json'))))))
PY
