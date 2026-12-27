set -eu
date -Is
nvidia-smi --id=1 --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --id=1 --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tmux list-sessions -F '#S' | grep '^wfp7_s08' || true
python3 -I -S -B - <<'PY'
import os,re,json,hashlib
from pathlib import Path
p=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
s=Path('/home/thsxw/wf_p7_cl1020/sets')
v=os.statvfs(s)
print('FREE',v.f_bavail*v.f_frsize)
print('S08',sorted(x.name for x in s.glob('s08_*')))
print('EVO',sorted(x.name for x in (p/'sets').glob('s08_*')))
for name in ('s08_rearm_chain','waiter_s08_later'):
    d=p/name
    records=[json.loads(x) for x in (d/'events.jsonl').read_bytes().splitlines() if x]
    for a in records:
        if a.get('kind') in ('armed','launch','segment_start','segment_end','stopped','failed','end','launched','started_again','done') or a==records[-1]:
            print(name,json.dumps(a)[:1100])
    if (d/'EXIT.json').is_file():print('EXIT',name,(d/'EXIT.json').read_text()[:500])
    if name=='waiter_s08_later':
        for f in sorted(d.glob('console_*.txt')):
            lines=[l for l in f.read_text(errors='replace').splitlines() if re.fullmatch(r'\S+ rows \d+, [\d.]+ per second',l)]
            for l in lines[-3:]:print(f.name,l)
        for a in records:
            if a['kind']!='segment_start':continue
            output=Path(a['output'])
            assert output.parent==s and output.name.startswith('s08_')
            f=output/'START.json'
            if f.is_file():
                doc=json.loads(f.read_bytes())
                print('START',output.name,doc.get('pid'),doc.get('time'))
            print('FLAGS',output.name,'failure',(output/'FAILED.json').is_file(),'seal',(output/'SEAL.json').is_file())
f=p/'RELEASE/RELEASE_P7_S08_LATER.json'
if f.exists():print('RELEASE',hashlib.sha256(f.read_bytes()).hexdigest())
PY
date -Is
