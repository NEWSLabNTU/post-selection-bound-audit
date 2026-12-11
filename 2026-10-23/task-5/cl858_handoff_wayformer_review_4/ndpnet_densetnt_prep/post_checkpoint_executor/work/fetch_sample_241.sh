set -eu
python3 -B - <<'PY'
import base64,json
from pathlib import Path
root=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1')
r=json.loads((root/'windows.jsonl').open().readline())
print('SAMPLE',json.dumps(dict(row=r,payload_b64=base64.b64encode((root/r['payload']).read_bytes()).decode())))
PY
