from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
O=T/'cl_mainline_coord_resume_20261226/takeover'
def txt(p):return p.read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scan(k,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print('cmd',k,sorted(set(verbs)),'paths/tokens',sorted(set(files)))
r=json.loads(txt(D/'records/parent_commands.json'))
print('commands observed',len(r),'expected 4')
assert len(r)==4
for i,(c,e) in enumerate(r,1):
    scan(i,c)
    print(i,'exit observed',e,'expected 0')
    assert e==0
print('01-02 premise 0/1: follow-up software pins, signed administrative references, prior handoff. Tool: local PowerShell.')
print('03-04 premise 1/2: only named original software and approved charge. No site, transport, private records or child. Archival and document tools beyond cutoff.')
for p in ('pin_parent.ps1','records/pin_parent.txt','records/parent_commands.json','scan_parent.py'):
    a=D/p
    print('C%d | sha | T5\\%s | %s'%(1538+('pin_parent.ps1','records/pin_parent.txt','records/parent_commands.json','scan_parent.py').index(p),a.relative_to(T),digest(a)))
for x in txt(D/'records/pin_parent.txt').splitlines():
    if re.match(r'^C\d+ \| sha \| ',x):print(x)
print('RESULT: PASS')
