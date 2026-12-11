nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current --format=csv
cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a || exit 1
python3 -B - <<'PY'
import json,hashlib
from pathlib import Path
d=json.loads(Path('bindings/MTR_NUPLAN_S20261006_LANDED.json').read_bytes())
f={k:v['value'] for k,v in d['fields'].items()}
for base,key in [(Path(f['unitraj_root']),'bound_source_sha256'),(Path(f['site_pth_bindings']['purelib']),'bound_import_sha256'),(Path('entry'),'entry_code_sha256')]:
    count=0
    for rel,want in f[key].items():
        p=base/rel
        got=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'missing'
        if got!=want: print('DIFFERENCE',key,rel,want,got)
        else: count+=1
    print('MATCHING',key,count,len(f[key]))
PY
