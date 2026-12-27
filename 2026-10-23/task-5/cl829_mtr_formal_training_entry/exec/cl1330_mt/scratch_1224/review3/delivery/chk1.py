import json, re, sys
from pathlib import Path
from hashlib import sha256
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
for p in sorted((R/'first_read_final/records/reviews_1224').glob('*.jsonl')):
    t=p.read_text('utf-8'); print('==',p.name,len(t.splitlines()))
    for i,l in enumerate(t.splitlines(),1):
        x=json.loads(l); print('  ',i,list(x)[:8],str(x)[:230].replace('\n',' '))
    for w in ('texts','DRAFT_DELIVERY','WATCH_MTR','5,867','same truth to the bit','6e7cea0f','a7c1ceb8'):
        print('   has',w,t.count(w))
print('all true digest', sha256(b'\x01'*30*5867).hexdigest())
t=(R/'scratch_1224/texts_findings.txt').read_text('utf-8')
print('real True',len(re.findall('real=True',t)),'False',len(re.findall('real=False',t)))
for name in ('from_c_1224','from_c_1224_b'):
    rows=(R/name/'MANIFEST.tsv').read_text('utf-8').splitlines()[1:]
    print(name,len(rows),sum(int(r.split('\t')[1]) for r in rows),set(r.split('\t')[5] for r in rows))
m=(Path('D:/Codex/2026-10-23/task-5/cl1343_c_drive_20261224/LEFT_MTR-WOMD-241_20261224_r2_DELETE.tsv')).read_text('utf-8').splitlines()
print(len(m), m[0][:200]); print(m[1][:200])
