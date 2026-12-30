from pathlib import Path
from hashlib import sha256
import re,json,sys
X=Path(__file__).resolve().parent
W=X.parents[5]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(i,s):
    pat=r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?'
    print(i,sorted(set(re.findall(pat,s))),sorted(set(re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I))))
count=0
for i,line in enumerate(open(sys.argv[1],'rb'),1):
    if i<16697:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 16697 through',i,'calls',count)
for file in 'pre09.py static09.py static09.ps1 assemble09.py assemble09.ps1 attach_run09.ps1 annex_run09.py receive09.ps1 candidate_30J/dispatch09.ps1 candidate_30J/pack09.py candidate_30J/foreground09.py post09.ps1 prep_admin09j.ps1 admin_page09j.py diag09j.ps1 diag09j2.ps1 records/self09j_0.ps1 records/self09j_1.ps1'.split():
    scan(file,(X/file).read_text(encoding='utf8'))