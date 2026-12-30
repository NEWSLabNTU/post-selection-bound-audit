from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[14]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,s):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
rows=[]
for j in range(2):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
print('observed',rows,'expected 1 to 8 zero')
assert rows==[(i,0) for i in range(1,9)]
paths=[A/'ND_SUPPORT8_ONCE_29Q_r2.md',A/'CLAIMS_ND_SUPPORT8_ONCE_29Q_r2.txt']+[(D/n).resolve() for n in 'PLAN.txt access_q.py annex_q.ps1 records/annex_q.txt records/issue.txt ../support_bind_r2.py ../dispatch3_r2.ps1 ../support_only.sh ../sw01/HANDOFF_SW_R2.md ../sw01/CLAIMS_HANDOFF_SW_R2.txt ../READBACK.json records/register.txt scan.py'.split()]+[D/f'records/cmd{j}.jsonl' for j in range(2)]
for i,p in enumerate(paths,7900):
    if p.suffix in ('.py','.ps1','.sh'):scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
out=(D/'records/issue.txt').read_text(encoding='utf16').splitlines()
print('reply observed',out.count('SUPPORT_READ_BACK'),'expected 1')
assert out.count('SUPPORT_READ_BACK')==1 and out[-1].startswith('return ')
print(out[0],out[-1])
print('RESULT: PASS')
