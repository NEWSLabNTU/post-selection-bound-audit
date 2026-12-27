set -eu
date -Is
nvidia-smi --id=1 --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tmux list-sessions -F 'SESSION #S'
python3 -I -B -S - <<'PY'
import json,hashlib,datetime
from pathlib import Path
p=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
root=Path('/home/thsxw/wf_p7_cl1020/sets')
for name in ['waiter_s08.json','RELEASE/RELEASE_P7_S08.json','RELEASE/RELEASE_P7_S08.json.sha256','waiter_s08/params_00_reference.json']:
    f=p/name
    if f.is_file():print('FILE',f,hashlib.sha256(f.read_bytes()).hexdigest())
for name in ['waiter_s08','handover_s08_main','waiter_s08_main','s08_main_first_2_start','s08_main_first_3_resume','s08_noise_from_ledger','s08_rearm_chain','waiter_s08_later']:
    d=p/name
    if (d/'events.jsonl').is_file():
        print(name)
        for l in (d/'events.jsonl').read_text().splitlines()[-4:]:print(l[:1200])
    if (d/'EXIT.json').is_file(): print('EXIT',name,(d/'EXIT.json').read_text()[:500])
for d in sorted(root.glob('s08_*')):
    print('DIR',d)
    if (d/'START.json').is_file():
        doc=json.loads((d/'START.json').read_bytes())
        print('START',doc.get('pid'),doc.get('time'),doc.get('params_sha256'))
    if (d/'SEAL.json').is_file():
        print('SEAL',hashlib.sha256((d/'SEAL.json').read_bytes()).hexdigest())
        if d.name=='s08_reference_xy30':
            hdr=json.loads((d/'HEADER.json').read_bytes())
            print('HEADER',{k:v for k,v in hdr.items() if k in ('finished','started','peak_reserved_bytes','windows','peak_allocated_bytes','batch')})
            print('BYTES',sum(x.stat().st_size for x in d.rglob('*') if x.is_file()))
print('EVO',list((p/'sets').glob('s08_*')))
PY
date -Is
