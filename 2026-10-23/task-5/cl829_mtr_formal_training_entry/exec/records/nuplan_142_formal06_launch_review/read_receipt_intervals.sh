set -eu
cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a
python3 -I -S -B - <<'PY'
import json
from pathlib import Path
from datetime import datetime
for r in sorted(Path('.').glob('*/control/requests/*.ready')):
    p=r.with_suffix('')
    doc=json.loads(p.read_bytes())
    a=p.parent.parent/'acks'/(Path(doc['checkpoint']['path']).name+'.archive_ack.json')
    print(json.dumps(dict(request=str(p),ready_to_ack_seconds=(a.stat().st_mtime_ns-r.stat().st_mtime_ns)/1e9,created_to_ack_seconds=a.stat().st_mtime-datetime.fromisoformat(doc['created_utc']).timestamp())))
PY
