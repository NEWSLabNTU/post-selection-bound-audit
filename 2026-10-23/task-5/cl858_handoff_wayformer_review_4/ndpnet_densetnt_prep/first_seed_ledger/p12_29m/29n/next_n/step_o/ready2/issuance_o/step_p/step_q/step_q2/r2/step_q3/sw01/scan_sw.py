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
for j in range(5):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
expected=[(i,int(i==15)) for i in range(1,32) if i not in range(19,23)]
print('observed',rows,'expected',expected)
assert rows==expected
paths=[A/'ND_SUPPORT8_ONCE_29Q.md',A/'CLAIMS_ND_SUPPORT8_ONCE_29Q.txt']+[D/n for n in 'PLAN.txt access_q.py annex_q.ps1 records/annex_q.txt records/issue.txt diagnose.py held_check.ps1 records/held_check.txt PLAN_R2.txt ../support_bind_r2.py ../dispatch3_r2.ps1 test_r2.py records/test_r2.txt records/repair.diff records/syntax.txt records/register.txt records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl records/cmd4.jsonl scan_sw.py ../support_bind.py ../dispatch3.ps1 ../support_only.sh'.split()]
for i,p in enumerate(paths,7800):
    p=p.resolve()
    if p.suffix in ('.ps1','.py','.sh'):scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for i in [5,9,14]:
    print(paths[i].name,read(paths[i])[-1],'expected RESULT: PASS')
    assert read(paths[i])[-1]=='RESULT: PASS'
print('RESULT: PASS')
