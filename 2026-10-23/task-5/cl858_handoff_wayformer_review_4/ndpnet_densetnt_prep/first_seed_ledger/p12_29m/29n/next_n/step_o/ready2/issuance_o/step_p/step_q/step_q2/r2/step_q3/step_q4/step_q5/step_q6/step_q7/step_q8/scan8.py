from pathlib import Path
import sys,json,re
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[18]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(k,body):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',body)
    files=re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',body,re.I)
    print(k,sorted(set(verbs)),sorted(set(files)))
rows=0
for n,line in enumerate(open(sys.argv[1],'rb'),1):
    if n<11883:continue
    if n>12247:break
    x=json.loads(line).get('payload',{})
    if x.get('type')=='custom_tool_call' and x.get('name')=='exec':
        rows+=1
        scan(n,x['input'])
print('original tool calls',rows)
def claim(k,p):
    print('C%d | sha | T5\\%s | %s'%(k,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
order=A/'ND_CUSTODY_JOIN_29Q8.md'
claim(8300,order)
claim(8301,A/'CLAIMS_ND_CUSTODY_JOIN_29Q8.txt')
for i,n in enumerate('PLAN8.txt mock8.py records/mock8.txt recover8.py hold8.ps1 records/hold8.txt diag8.ps1 records/diag8.txt WHY8.txt hold8.diff hold8_r2.ps1 records/hold8_r2.txt RESUME8.txt status8.ps1 records/status8.txt inventory8.py records/inventory8.txt ordinary8.json local8.json join8.py pack8.py dispatch8.ps1 verify8.py records/verify8.txt access8.py access8_r2.py annex8.ps1 records/annex8.txt CALL8.txt records/register8.txt scan8.py'.split(),8302):
    p=D/n
    if p.suffix in ('.py','.ps1'):scan(n,p.read_text(encoding='utf8'))
    claim(i,p)
for line in order.read_text(encoding='utf-8-sig').splitlines():
    if re.match(r'^C[0-9]+ \| sha ',line):
        key,_,path,pin=line.split(' | ')
        if sha256((T/path[3:]).read_bytes()).hexdigest()!=pin:raise ValueError(key)
        print(line)
print('RESULT: PASS')
