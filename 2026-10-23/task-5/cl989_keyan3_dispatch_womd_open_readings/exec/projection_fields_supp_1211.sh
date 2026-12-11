set -eu
python3 -B - <<'PY'
import hashlib, json
from pathlib import Path
b = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/joint/PROJECTION_SIGN.json').read_bytes()
assert hashlib.sha256(b).hexdigest() == '799d7be12d959f55931e046a1ae6219e60e2e599a1d90fafe37c3da930da9e7a'
v = json.loads(b)
fields = ('seed_qualifier','sentence_B_clause','qualifier_text','suppressed','windows_aligned')
out = {'site': {k:v['site'][k] for k in fields}, 'seeds': {s:{k:v['seeds'][s][k] for k in ('point','suppressed')} for s in ('20261006','20261007','20261008')}}
print(json.dumps(out, ensure_ascii=False, indent=2))
PY
