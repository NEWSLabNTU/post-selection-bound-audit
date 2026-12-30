from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[13]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,s):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
rows=[]
for j in range(7):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
print('raw',rows)
paths=[A/'PRIMARY_ASSEMBLY_29Q.md']+[D/n for n in 'support_only.sh dispatch3.ps1 support_bind.py READBACK.json phase.py deploy_q2.py PLAN3.txt make3.py records/make3.txt stage3.ps1 records/stage3.txt PLAN_ISSUE.txt check_issue.py records/check_issue.txt parse.ps1 records/parse.txt zero3.py records/zero3.txt records/first.txt records/diagnosis.txt records/lookup0.ps1 lookup_r2/cause.diff lookup_r2/lookup1.ps1 records/lookup1.txt records/extra.txt records/register.txt audit3.py records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl records/cmd4.jsonl records/cmd5.jsonl records/cmd6.jsonl'.split()]+[A/'CLAIMS_PRIMARY_ASSEMBLY_29Q.txt']
for i,p in enumerate(paths,7600):
    if p.suffix=='.py':scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for p in (paths[9],paths[11],paths[14],paths[16],paths[18]):
    print(p.name,read(p)[-1],'expected RESULT: PASS')
    assert read(p)[-1]=='RESULT: PASS'
for x in read(paths[18]):
    if re.match(r'^C\d+ \| sha \| ',x):print(x)
for p in [paths[1],paths[2],paths[3],paths[4],paths[5],paths[6],paths[7],paths[8],paths[10],paths[12],paths[13],paths[15],paths[17]]:print('after',p.name,sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
