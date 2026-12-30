from pathlib import Path
from hashlib import sha256
import re,json,sys
X=Path(__file__).resolve().parent
W=X.parents[2]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(i,s):
    pat=r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?'
    print(i,sorted(set(re.findall(pat,s))),sorted(set(re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I))))
count=0
for i,line in enumerate(open(sys.argv[1],'rb'),1):
    if i<13401:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 13401 through',i,'calls',count)
def claim(i,p):
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
for i,p in enumerate((A/'ND_RUN_30F_r3.md',A/'CLAIMS_ND_RUN_30F_r3.txt',W/'dispatch_live_e.ps1',W/'pack_live_e.py',W/'join_live.py',T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'),8700):
    claim(i,p)
for i,n in enumerate('PLAN_F.txt pre_f.py records/pre_f.txt annex_f.py attach_f.ps1 receive_f.ps1 records/receive_f.txt reason_f.ps1 records/reason_f.txt classify_f.ps1 records/classify_f.txt PLAN_F2.txt revise_f.py records/revise_f.txt annex_f2.py attach_f2.ps1 receive_f2.ps1 annex_f2.py.diff attach_f2.ps1.diff receive_f2.ps1.diff records/receive_f2.txt review_f.py review_call_f.ps1 records/review_call_f.txt scan_f.py'.split(),8710):
    p=X/n
    if p.suffix in ('.py','.ps1'):scan(n,p.read_text(encoding='utf8'))
    claim(i,p)
print('administrative inventory only')
