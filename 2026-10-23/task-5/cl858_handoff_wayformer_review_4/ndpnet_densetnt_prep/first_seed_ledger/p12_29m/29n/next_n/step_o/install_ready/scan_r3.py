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
prefix=json.loads(txt(D/'records/r3prefix.json'))
rows=[]
for j in range(2):
    for raw in txt(D/f'records/r3cmd{j}.jsonl').splitlines():
        i,e,b=json.loads(raw)
        rows.append((i,e))
        scan(i,prefix+b)
print('commands',len(rows),'expected 18','errors',[i for i,e in rows if e],'expected []')
assert rows==[(i,0) for i in range(1,19)]
for name in 'zero_r3 bind_check annex_r3Draft annex_r3Gate review_r3'.split():
    end=txt(D/('records/'+name+'.txt')).splitlines()[-1]
    print(name,end,'expected RESULT: PASS')
    assert end=='RESULT: PASS'
paths=[O/'ND_PRIVATE_REQUEST_BIND_29O.md',O/'CLAIMS_ND_PRIVATE_REQUEST_BIND_29O.txt']+[D/k for k in "zero_r3.ps1 records/zero_r3.txt PLAN_R3.txt R3_PINS.txt issuer_r3.py bind_check.py records/bind.diff records/bind_check.txt annex_r3.ps1 records/annex_r3Draft.txt records/annex_r3Gate.txt review_r3.ps1 records/review_r3.txt scan_r3.py records/register_r3.txt records/r3prefix.json records/r3cmd0.jsonl records/r3cmd1.jsonl CLAIMS_HANDOFF_CONTACT_R2.txt".split()]
for p in paths+[D/'dispatch_r3.ps1']:
    if p.suffix in ('.py','.ps1'):scan(p.name,txt(p))
for n,p in enumerate(paths,1400):print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
p=D/'dispatch_r3.ps1'
print('C6581 | exec | T5\\%s | %s'%(p.relative_to(T),digest(p)))
for row in txt(paths[0]).splitlines():
    if re.match(r'^C\d+ \| sha \| ',row):print(row)
print('RESULT: PASS')
