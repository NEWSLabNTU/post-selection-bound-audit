"""Raw exact-path metadata only; no verdict, no recursive search, no writes."""
from pathlib import Path
import datetime,json
paths=[Path('/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/LEDGER.jsonl'),Path('/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/ledger/LEDGER.jsonl')]
out=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),paths=[])
for p in paths:
    row=dict(path=str(p))
    try:
        s=p.stat();row.update(size=s.st_size,mode=s.st_mode,mtime_ns=s.st_mtime_ns)
    except OSError as exc:row['exception']=repr(exc)
    out['paths'].append(row)
print(json.dumps(out))
