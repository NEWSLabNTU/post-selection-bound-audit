set -eu
date -Is
nvidia-smi --id=1 --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tmux list-sessions -F '#S'
python3 -I -B -S - <<'PY'
from pathlib import Path
import json,hashlib,os,re
p=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
s=Path('/home/thsxw/wf_p7_cl1020/sets')
for root in (s,p):
    stat=os.statvfs(root)
    print('SPACE',root,stat.f_bavail*stat.f_frsize)
    print('VISIBLE',root,[f.name for f in (root if root==s else p/'sets').glob('s08_*')])
for name in ('waiter_s08','handover_s08_main','waiter_s08_main','s08_main_first_2_start','s08_main_first_3_resume','s08_noise_from_ledger','s08_rearm_chain','waiter_s08_later'):
    d=p/name
    if (d/'events.jsonl').is_file():
        for line in (d/'events.jsonl').read_text().splitlines()[-8:]:
            print('EVENT',name,line[:1600])
    if (d/'EXIT.json').is_file(): print('EXIT',name,(d/'EXIT.json').read_text().strip()[:500])
for name in ('s08_reference_xy30','s08_full_actions'):
    d=s/name
    for leaf,keys in [('START.json',['time','pid','params_sha256']),('HEADER.json',['windows','batch','seconds','peak_reserved_bytes','peak_allocated_bytes','finished','actions','forward_and_write_seconds']),('SEAL.json',['status','time'])]:
        f=d/leaf
        if f.is_file():
            b=f.read_bytes()
            doc=json.loads(b)
            print('META',name,leaf,hashlib.sha256(b).hexdigest(),json.dumps({k:doc[k] for k in keys if k in doc}))
            if leaf=='SEAL.json':
                print('OUTPUT_BYTES',name,sum(x.stat().st_size for x in d.rglob('*') if x.is_file()))
log=p/'waiter_s08_main/console_00_actions.txt'
if log.is_file():
    lines=[l for l in log.read_text(errors='replace').splitlines() if re.search(r'actions \d+ of \d+',l)]
    for l in lines[-4:]:print('PROGRESS',l)
rel=p/'RELEASE/RELEASE_P7_S08_MAIN.json'
if rel.is_file():
    b=rel.read_bytes()
    j=json.loads(b)
    print('MAIN_RELEASE',hashlib.sha256(b).hexdigest(),j['card'],j['segments'][0]['output'])
PY
date -Is
