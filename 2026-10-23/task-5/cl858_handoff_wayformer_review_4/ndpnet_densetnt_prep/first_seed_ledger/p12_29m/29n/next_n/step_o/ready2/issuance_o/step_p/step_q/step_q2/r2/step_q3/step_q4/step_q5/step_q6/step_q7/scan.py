from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[17]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,s):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
rows=[]
for j in range(25):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
print('observed',rows,'expected 1 to 96 zero except #60 retained v6 refusal')
assert rows==[(i,int(i==60)) for i in range(1,97)]
paths=[A/'ND_SCOPE_29Q7.md',A/'CLAIMS_ND_SCOPE_29Q7.txt']+[(D/n).resolve() for n in 'PLAN7.txt admit7.py book7.py BOOK_PLAN.txt check7.py records/check7.txt TWO_PLAN.txt two7_r2.ps1 records/two7_r2.txt diag7.ps1 records/diag7.txt target7.ps1 records/target7.txt REPAIR_PLAN.txt access7.py repair7.ps1 records/repair7.txt ../PLAN6.txt ../stage6.ps1 ../records/stage6.txt ../zero6.py ../records/zero6.txt ../ordinary.json ../foreground6_r3.py ../pack6_r3.py ../dispatch6_r2.ps1 ../records/syntax6.txt ../test6.py ../records/test6.txt ../access6.py ../annex6.ps1 ../records/annex6.txt ../foreground6.py ../foreground6_r2.py ../pack6.py ../pack6_r2.py ../dispatch6.ps1 two7.ps1 records/register.txt scan.py'.split()]+[D/f'records/cmd{j}.jsonl' for j in range(25)]
for i,p in enumerate(paths,8200):
    if p.suffix in ('.py','.ps1','.sh'):scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for i,n in enumerate(['P12_REAL_ADMISSION_29Q6','ND_BOOK_29Q7','ND_TWO_BYTES_29Q7']):
    for j,p in enumerate([A/(n+'.md'),A/('CLAIMS_'+n+'.txt')]):
        print('C%d | sha | T5\\%s | %s'%(8280+i*2+j,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
import difflib
for n in ('access6.py','annex6.ps1'):
    p=D.parent/n
    q=D/('access7.py' if n.endswith('py') else 'repair7.ps1')
    print('\n'.join(difflib.unified_diff(read(p),read(q),fromfile=p.name,tofile=q.name,lineterm='')))
print('RESULT: PASS')
