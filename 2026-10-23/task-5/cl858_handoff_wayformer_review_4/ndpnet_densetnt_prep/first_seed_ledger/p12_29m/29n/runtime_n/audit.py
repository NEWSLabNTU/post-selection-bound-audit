import json,re
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[5]
R=D.parent/'ready_n'
O=T/'cl_mainline_coord_resume_20261226/takeover'
P=T/'cl1329_keyan11/primary_29a/p12_29h'
def read(p):return p.read_text(encoding='utf-8-sig')
def show(k,c):
    match=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|remove|del|erase|clear-content|set-content|add-content|out-file|new-item|unlink|rmtree|kill|taskkill|stop-process|mv|move|move-item|ssh|scp|sudo|chmod|chown|rsync|start-process|truncate|copy-item|push)(?![\w.-])|writealltext|createdirectory|write_text|write_bytes|>>?',c)
    names=re.findall(r'[\w.\-$/\\]+\.(?:txt|md|py|ps1|tsv|jsonl?)\b|\$pins\[\d+\]',c,re.I)
    print('item',k,sorted(set(match)),'names',sorted(set(names)))
lines=read(D/'records/cmd1.jsonl').splitlines()+read(D/'records/cmd2.jsonl').splitlines()
pre=json.loads(lines.pop(0))
seen=[]
for t in lines:
    i,rc,p,c=json.loads(t)
    seen.append((i,rc))
    show((i,rc),pre*p+c)
print('coverage',len(seen),'expected 22', 'nonzero',[i for i,x in seen if x],'expected 7')
assert seen==[(i,int(i==7)) for i in range(1,23)]
paths=[O/'P12_JOINT_RUNTIME_29N.md',O/'CLAIMS_P12_JOINT_RUNTIME_29N.txt',R/'HANDOFF_NDP_29N_READY.md',R/'CLAIMS_HANDOFF_NDP_29N_READY.txt',P/'link_h/common_link.py',P/'r4/entry_h.py']
paths += [D/f for f in 'zero.ps1 records/zero.txt PLAN.md runtime_n.py verify.py run.ps1 records/run.txt records/first.txt records/cmd1.jsonl records/cmd2.jsonl records/locator.txt audit.py'.split()]
for i,p in enumerate(paths,801):
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
    if p.parent==D and p.suffix in ('.ps1','.py'):show(p.name,read(p))
for doc,ids in [(paths[0],(13,27,1800,4038,5800,5806,5878,5920,5922,5927,5978,5996,6017,6019,6045,6046,6054,6055,6067,6068,6070)),(paths[2],(105,116,117,118,209,212,215,223,709,710,711,746,772,776,777,3875,5960))]:
    for i in ids:
        row,=[s for s in read(doc).splitlines() if s.startswith('C%d | sha | '%i)]
        print(row)
print('unexpanded dependencies and packaging: see register')
print('RESULT: PASS')
