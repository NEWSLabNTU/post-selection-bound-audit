set -eu
date -Is
cd /tmp3/thsxw_mtr_formal
python3 -ISB - <<'PY'
import json,hashlib,os
from pathlib import Path
a=Path('runs/cl829-mtr-nuplan-s20261007-a0001/runs')
for b in a.glob('*/timing_rank0.jsonl'):
    f=b.open('rb')
    f.seek(max(0,os.fstat(f.fileno()).st_size-2000000))
    lines=f.read().splitlines()[1:-1]
    if not lines:continue
    x=json.loads(lines[-1])
    print('TIMING KEYS',sorted(x))
    for l in (lines[-1001] if len(lines)>1000 else lines[0],lines[-101] if len(lines)>100 else lines[0],lines[-1]):
        x=json.loads(l)
        print('TIMING', {k:v for k,v in x.items() if k in ('epoch','step','global_step','batch','batch_idx','samples','t_end_s','t_start_s','end_s','start_s','monotonic_end_s','batch_end_s','batch_start_s','time')})
for seed in ['07','08']:
    k=Path('control/cl829-mtr-nuplan-s202610'+seed)
    for f in k.glob('MTR_NUPLAN_S*_CANDIDATE.json'):
        raw=f.read_bytes()
        print('CONFIG',f,hashlib.sha256(raw).hexdigest())
        def walk(x,p):
            if isinstance(x,dict):
                for key,y in x.items():walk(y,p+'.'+key)
            elif isinstance(x,str) and x.startswith('/') and any(k in p.lower() for k in ['train_h5','train_data','input_root','cache_dir','cache_root','train_root','train_dir','dataset_dir','dataset_root','h5_root']):
                print('ROOT',p,x[:100])
        walk(json.loads(raw),'')
r=Path('mtr0708_resume')
k=Path('control/cl829-mtr-nuplan-s20261008')
for p in [k/'controlled_stop.json',k/'controlled_stop_a0001_used.json',k/'resume_a0002',k/'RELEASE_RESUME_AFTER_STOP_S08.json',Path('runs/cl829-mtr-nuplan-s20261008-a0002'),r/'state_08_r2',r/'watch_08_r2_stdout.txt',r/'package_r2_after_stop/SUMS.sha256']:
    print('PRESENT' if os.path.lexists(p) else 'ABSENT',str(p))
PY
date -Is
