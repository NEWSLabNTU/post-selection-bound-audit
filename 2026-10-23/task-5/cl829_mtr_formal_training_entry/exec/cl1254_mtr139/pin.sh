set -eu
cd /home/thsxw/cl1254_mtr139
grep -q ' 0$' EXIT.txt
sha256sum -c outputs.sha256 --quiet
sha256sum -c inputs.sha256 --quiet
/usr/bin/python3 -IB - <<'PY'
import json,hashlib
from pathlib import Path as P
A=P('/var/tmp/thsxw_mtr_womd07_139_20261210')
items=json.loads((A/'full_inputs/INPUT.json').read_bytes())['windows']
for s in ['07','08']:
 cases=json.loads(P(s+'.summary').read_bytes())['selectors']
 for k in sorted(set(c[0] for c in cases)):
  assert k<(5858 if s=='07' else 3645)
  root=A if s=='07' else P('/var/tmp/thsxw_mtr_womd08_139_20261212')
  for key in ['formal','certificate','inputs']:
   if key=='inputs':base=A/'full_inputs';r=items[k]
   else:
    base=root/'production'/key
    r=json.loads((base/'LEDGER.jsonl').read_bytes().splitlines()[k])
   p=base/r['file']
   assert base in p.resolve().parents
   print(key,r['sha256'],p,flush=True)
   assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
PY
