python3 -B - <<'PY'
from pathlib import Path
import hashlib,json
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
assert hashlib.sha256((w/'entry/predict_ledger_133.py').read_bytes()).hexdigest()=='68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109'
for n in ['sample_densetnt_20261006_terminal','sample_densetnt_20261006_terminal_r2']:
 p=w/n;print(json.dumps(dict(path=str(p),exists=p.exists(),files=[x.name for x in p.iterdir()] if p.exists() else [])))
PY
