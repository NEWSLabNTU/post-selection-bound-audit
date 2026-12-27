import json
from hashlib import sha256
from pathlib import Path
F=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
a=json.loads((F/'dress/receipts_4/RELEASE.json').read_bytes()); b=json.loads((F/'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes())
print('sha of pass release', sha256((F/'dress/receipts_4/RELEASE.json').read_bytes()).hexdigest())
def flat(x,at=''):
    if isinstance(x,dict) and x:
        o={}
        for k,v in x.items(): o.update(flat(v,at+'/'+k))
        return o
    return {at:json.dumps(x,ensure_ascii=False)}
fa,fb=flat(a),flat(b)
for k in sorted(set(fa)|set(fb)):
    if fa.get(k)!=fb.get(k): print(k,'|',(fa.get(k) or '-')[:120],'->',(fb.get(k) or '-')[:120])
print('equal top-level:',[k for k in b if a.get(k)==b[k]], 'code_root',b['code_root'], 'poll', b.get('poll_seconds'))
print('science', json.dumps(b['science'],ensure_ascii=False)[:600])
print('labels_diff', a.get('labels'))
def H(p): return sha256(p.read_bytes()).hexdigest()
print('parent41', H(F/'code/parent41.py'))
t=(F/'DRAFT_DELIVERY_20261224.md').read_text('utf-8')
for w in ('mtr_womd_first_read_4','mtr_womd_first_read_','code_root','C:/Program','Git Bash','NDPNet','T5\\','cl829_mtr','latest_consecutive','893','555','618','/home'):
    print(w, [i for i,l in enumerate(t.split('\n'),1) if w in l])
w=(F/'WATCH_MTR_WOMD_FIRST_READ_20261224.md').read_text('utf-8')
print('watch first_read_4', 'mtr_womd_first_read_4' in w)
