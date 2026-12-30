from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[15]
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
print('observed',rows,'expected 1 to 30 zero')
assert rows==[(i,0) for i in range(1,31)]
paths=[A/'P12_SIDE_AND_P09_LINK_29Q5.md',A/'CLAIMS_P12_SIDE_AND_P09_LINK_29Q5.txt']+[(D/n).resolve() for n in 'dispatch5.ps1 side_bind.py stage5.ps1 PLAN5.txt test5.py records/test5.txt parse5.ps1 records/parse5.txt records/stage5.txt ACCESS5.txt ISSUE5.txt PORT_PLAN5.txt port5.py test_port5.py records/test_port5.txt PORT5.txt sw5/PLAN.txt sw5/access_q.py sw5/annex_q.ps1 sw5/records/annex_q.txt sw5/records/issue.txt records/register.txt scan.py'.split()]+[D/f'records/cmd{j}.jsonl' for j in range(7)]
for i,p in enumerate(paths,8100):
    if p.suffix in ('.py','.ps1','.sh'):scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for name,i in [('ND_SIDE3_ONCE_29Q5_r2.md',8132),('CLAIMS_ND_SIDE3_ONCE_29Q5_r2.txt',8133)]:
    p=A/name
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for i in [7,9,10,16,21]:
    print(paths[i].name,read(paths[i])[-1],'expected RESULT: PASS')
    assert read(paths[i])[-1]=='RESULT: PASS'
out=read(paths[22])
print('receipt observed',out.count('SIDE_READ_BACK'),'expected 1')
assert out.count('SIDE_READ_BACK')==1 and out[-1].startswith('return ')
print(out[0],out[-1])
for i in [7,16]:
    for line in read(paths[i]):
        if re.match(r'^C\d+ \| sha \| ',line):print(line)
print('RESULT: PASS')
