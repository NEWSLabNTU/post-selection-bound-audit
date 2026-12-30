from pathlib import Path
import json,sys,re
from hashlib import sha256
D=Path(__file__).resolve().parent
W=D.parent.parent
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def claim(n,p):
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
def scan(n,s):
    pattern=r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?'
    print(n,sorted(set(re.findall(pattern,s))),sorted(set(re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I))))
count=0
for i,line in enumerate(open(sys.argv[1],'rb'),1):
    if i<12822:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 12822 through',i,'calls',count)
c=A/'ND_AUTHORITY_30C.md'
claim(8500,c)
claim(8501,A/'CLAIMS_ND_AUTHORITY_30C.txt')
for s in c.read_text(encoding='utf8').splitlines():
    if re.match(r'C\d+ \| sha \| T5',s):
        _,_,n,p=s.split(' | ')
        assert sha256((T/n[3:]).read_bytes()).hexdigest()==p
        print(s)
for i,name in enumerate('PLAN.txt custody.py hold30.ps1 records/mock.txt records/actual.txt r2/WHY.txt r2/revise.py r2/records/revise.txt r2/custody.diff r2/hold30.diff custody_r2.py hold30_r2.ps1 r2/shape.py r2/records/shape.txt r2/records/keeper.txt r2/scan.py'.split(),8502):
    p=D.parent/name
    if p.suffix in ('.py','.ps1'):scan(name,p.read_text(encoding='utf8'))
    claim(i,p)
reg=json.loads((W.parent/'local8.json').read_bytes())
for i,k in enumerate(('J','K','client_q.py','parent_q.py'),8518):
    p,h=reg[k]
    assert sha256((T/p).read_bytes()).hexdigest()==h
    claim(i,T/p)
for i,n in enumerate(('P','U'),8522):
    p,h=json.loads((W/'ordinary30a.json').read_bytes())[n]
    assert sha256((T/p).read_bytes()).hexdigest()==h
    claim(i,T/p)
claim(8524,W.parent/'annex8.ps1')
claim(8525,W.parent.parent/'two7_r2.ps1')
print('RESULT: PASS')
