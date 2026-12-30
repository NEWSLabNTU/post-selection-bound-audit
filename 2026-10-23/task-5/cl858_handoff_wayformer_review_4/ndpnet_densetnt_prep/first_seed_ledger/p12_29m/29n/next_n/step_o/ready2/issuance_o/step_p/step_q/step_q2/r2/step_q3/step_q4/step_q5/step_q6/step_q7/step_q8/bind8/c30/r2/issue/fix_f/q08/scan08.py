from pathlib import Path
from hashlib import sha256
import re,json,sys
X=Path(__file__).resolve().parent
W=X.parents[4]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(i,s):
    pat=r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?'
    print(i,sorted(set(re.findall(pat,s))),sorted(set(re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I))))
count=0
for i,line in enumerate(open(sys.argv[1],'rb'),1):
    if i<14919:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 14919 through',i,'calls',count)
for file in 'build08.py check08.py custody08.py custody08i.py dispatch08.ps1 dispatch08i.ps1 final08.py fix08.py foreground08.py foreground08i.py front08.py hold08.ps1 hold08i.ps1 join08.py join08i.py numpy08.py pack08.py pack08i.py prepare08.py prepare08i.py release08.py release08i.py stage08.ps1 startup08.py verify08i.py whywin08.py wire08.py fixed/side/service_q3.py release/support/parent/parent_q.py rev/entry_h.py'.split():
    scan(file,(X/file).read_text(encoding='utf8'))