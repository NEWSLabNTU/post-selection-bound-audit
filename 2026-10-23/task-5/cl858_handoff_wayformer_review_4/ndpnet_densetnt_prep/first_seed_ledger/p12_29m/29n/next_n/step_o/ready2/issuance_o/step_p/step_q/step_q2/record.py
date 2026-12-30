from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).resolve().parent
T=D.parents[11]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,s):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
rows=[]
for j in range(4):
    for row in read(D/f'records/cmd{j}.jsonl'):
        i,e,c=json.loads(row)
        rows.append((i,e))
        scan(i,c)
print('Raw command exits (first refusal retained)',rows)
paths=[A/'JOINT_LIVE_SOURCES_29Q.md',A/'CLAIMS_JOINT_LIVE_SOURCES_29Q.txt']+[D/n for n in 'zero.py records/zero.txt PLAN.txt issuer_joint.py control_joint.py bundle.py check_joint.py records/check_joint.txt records/good/child.txt outer.py records/register.txt record.py records/cmd0.jsonl records/cmd1.jsonl records/cmd2.jsonl records/cmd3.jsonl'.split()]
for i,p in enumerate(paths,7400):
    if p.suffix=='.py':scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for p in (paths[3],):
    print(p.name,read(p)[-1],'expected RESULT: PASS')
    assert read(p)[-1]=='RESULT: PASS'
for x in read(paths[3]):
    if re.match(r'^C\d+ \| sha \| ',x):print(x)
for p,ids in ((paths[8],(47,137,139)),(paths[5],(108,109,110,111,112,113)),(paths[9],(17,18,19,20,29,31))):
    for i in ids:print(p.name,i,read(p)[i-1])
print('ARCHIVE ONLY - JOINT STOPPED')
