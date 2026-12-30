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
    if i<15608:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 15608 through',i,'calls',count)
for file in 'pre08i.py annex_run08i.py annex_run08i_r2.py attach_run08i.ps1 attach_run08i_r2.ps1 receive08i.ps1 receive08i_r2.ps1 dispatch08i.ps1 pack08i.py why08i.ps1 post08i_checked.ps1 why_wrapper08i.ps1 why_wrapper08i.py locate08i.py locate08i.ps1 locate08i_offset.py locate08i_offset.ps1'.split():
    scan(file,(X.parent/file).read_text(encoding='utf8'))
for file in 'build30j.py stage09.ps1 projection09.ps1 custody09.py hold09.ps1 audit30j.py audit30j.ps1 candidate_30J/pack09.py candidate_30J/join09.py candidate_30J/foreground09.py candidate_30J/dispatch09.ps1 make09.py audit09.py audit09.ps1 review/dispatch09.ps1 review/pack09.py review/foreground09.py review/join09.py review/side4.py review/phase.py'.split():
    scan(file,(X/file).read_text(encoding='utf8'))