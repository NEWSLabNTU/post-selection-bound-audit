set -eu
python3 -B - <<'PY'
import datetime,json
from pathlib import Path
r=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1')
p=r/'native_v1.tar'
print(json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(),archive_bytes=p.stat().st_size if p.exists() else 0,expected_bytes=2661324800,readback_complete=(r/'native_v1/readback_118_summary.json').exists())))
PY
