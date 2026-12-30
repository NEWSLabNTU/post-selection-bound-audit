from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[4]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,s):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
rows=[]
for j in range(3):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
print('observed',rows,'expected 1 to 24 zero')
assert rows==[(i,0) for i in range(1,25)]
paths=[A/'AUX_LOCAL_GAPS_29P.md',A/'CLAIMS_AUX_LOCAL_GAPS_29P.txt',D.parent/'HANDOFF_NDP_29L.md', D.parent/'CLAIMS_HANDOFF_NDP_29L.txt']+[D/n for n in 'zero.py records/zero.txt PLAN.txt port_p.py check.py records/check.txt records/register.txt records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl scan.py'.split()]
for i,p in enumerate(paths,7200):
    if p.suffix=='.py':scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for p in (paths[5],paths[9]):
    print(p.name,read(p)[-1],'expected RESULT: PASS')
    assert read(p)[-1]=='RESULT: PASS'
for x in read(paths[5]):
    if re.match(r'^C\d+ \| sha \| ',x):print(x)
print('RESULT: PASS')
