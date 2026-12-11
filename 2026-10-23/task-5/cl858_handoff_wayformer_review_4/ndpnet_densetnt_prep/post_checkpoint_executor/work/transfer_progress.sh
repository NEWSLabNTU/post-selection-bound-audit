set -eu
python3 -B - <<'PY'
from pathlib import Path
import json,datetime
root=Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_v1/payloads')
files=list(root.iterdir())
print(json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(),received_files=len(files),received_bytes=sum(p.stat().st_size for p in files))))
PY
