from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[12]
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
print('observed',rows,'expected 1 to 9 zero')
assert rows==[(i,0) for i in range(1,10)]
paths=[D.parent/'STOP_JOINT_29Q.md',D.parent/'CLAIMS_STOP_JOINT_29Q.txt']+[D/n for n in 'CAUSE_PLAN.txt before.py records/before.txt records/changes.diff check_r2.py records/check_r2.txt records/good/child.txt records/changed/child.txt CALL_R2.txt records/register.txt records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl finish.py'.split()]
for i,p in enumerate(paths,7500):
    if p.suffix=='.py':scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for p in (paths[4],paths[7]):
    print(p.name,read(p)[-1],'expected RESULT: PASS')
    assert read(p)[-1]=='RESULT: PASS'
for x in read(paths[4]):
    if re.match(r'^C\d+ \| sha \| ',x):print(x)
for p,pin in [(paths[2],'2b778925cfd36c6ba9ee1183e73bdbe678022938df36e5e4bbe1cb354d29e76f'),(paths[6],'5ee59dc6f5d94280a697103a11939c357e93479691e20d872faf42d5cec20ab5'),(paths[3],'5fbb7fb5c8c34978d627b68a4890944c133af5823efc3fe5f4b24476bf026adb')]:
    x=sha256(p.read_bytes()).hexdigest()
    print('after',p.name,x,'expected',pin)
    assert x==pin
for line in read(paths[4]):
    if line.startswith('C7268 | sha | '):
        b=(T/line.split(' | ')[2][3:]).read_bytes()
        digest=sha256(b).hexdigest()
        assert digest==line.split(' | ')[3]
        print('actual embedded CLIENT line bytes',len(('CLIENT='+repr((b,digest))+'\\n').encode()))
print('RESULT: PASS')
