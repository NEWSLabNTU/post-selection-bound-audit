nvidia-smi
set -eu
/usr/bin/python3 -ISB - <<'PY'
import json
from datetime import datetime
from pathlib import Path
root=Path('/home/thsxw/cl812_s06_rehearsal_01')
batch=root/'s06_batches_02'
print('TIME', datetime.now().astimezone().isoformat())
for p in [root/'ledgers/formal',batch/'assembly',batch/'interrupted']:
    rows=[f.stat() for f in p.iterdir() if f.is_file()]
    print('DIRECTORY',p,'files',len(rows),'bytes',sum(r.st_size for r in rows),'last_mtime',max((r.st_mtime for r in rows),default=None))
for name in ('formal.verified.json','partial.verified.json'):
    file=batch/name
    print('RECEIPT',name,'exists',file.exists(),'size',file.stat().st_size if file.exists() else None)
print('numbered_batches',len(list(batch.glob('batch_*.bin'))))
PY
