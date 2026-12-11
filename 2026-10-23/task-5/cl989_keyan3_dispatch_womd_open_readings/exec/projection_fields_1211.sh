set -eu
python3 -B - <<'PY'
import hashlib,json
from pathlib import Path
b=Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/PROJECTION_SIGN.json').read_bytes()
assert hashlib.sha256(b).hexdigest()=='799d7be12d959f55931e046a1ae6219e60e2e599a1d90fafe37c3da930da9e7a'
v=json.loads(b)
out={k:v[k] for k in ('status','analysis_status','gates','n_passing')}
out['site']={k:v['site'][k] for k in ('mean','companion_mean','intervals','K_seed_range','tier','reading_text') if k in v['site']}
out['disclosure']=v['disclosure']
print(json.dumps(out,ensure_ascii=False,indent=2))
PY
