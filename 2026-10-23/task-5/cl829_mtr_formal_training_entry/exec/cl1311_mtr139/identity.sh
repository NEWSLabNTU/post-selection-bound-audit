set -eu
date -Is
/usr/bin/python3 -IB - <<'PY'
import os, json, hashlib
from pathlib import Path
for s,r,a in [('07','20261210','a0008'),('08','20261212','a0004')]:
 d=Path(f'/var/tmp/thsxw_mtr_womd{s}_139_{r}')
 raw=(d/f'config_s{s}_{a}.json').read_bytes()
 print(s,hashlib.sha256(raw).hexdigest())
 x=json.loads(raw)
 print({k:x['fields'][k]['value'] for k in ('seed','data_order_seed','max_epochs','run_identity','required_process_env')})
 print(x['mtr']['dataset'].keys() if isinstance(x['mtr']['dataset'],dict) else 'no dataset keys')
 print(json.loads((d/'production/formal/RUN_IDENTITY.json').read_bytes())['training_record'])
 print('links',[(f.name,f.is_symlink(),f.resolve()) for f in (d/'production'/ 'formal'/ 'RUN_IDENTITY.json',d/f'production_s{s}.py')])
PY
A=/var/tmp/thsxw_mtr_womd07_139_20261210
ls -ld "$A/runtime/bin/python" "$A/full_inputs" /var/tmp/thsxw_mtr_womd08_139_20261212/s07
lsblk -no NAME,ROTA /dev/nvme0n1p2 /dev/sda1
command -v tmux
date -Is
