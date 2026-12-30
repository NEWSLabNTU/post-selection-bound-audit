from pathlib import Path
from hashlib import sha256
import re,json,sys
X=Path(__file__).resolve().parent
W=X.parents[3]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def scan(i,s):
    pat=r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?'
    print(i,sorted(set(re.findall(pat,s))),sorted(set(re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I))))
count=0
for i,line in enumerate(open(sys.argv[1],'rb'),1):
    if i<14450:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 14450 through',i,'calls',count)
for file in 'access_build.py static07.py static07.ps1 static07b.py static07b.ps1 assemble_build.py assemble07.py assemble07.ps1 assemble07h.py assemble07h.ps1 annex_build07.py annex07.py attach07.ps1 annex07h.py attach07h.ps1 pre07.py annex_run07.py attach_run07.ps1 receive07.ps1 review07.py review_call07.ps1 observe07.sh read07.ps1 check_admin07.py build_obs07.py admin_page07.py prep_admin07.ps1 why_admin07.ps1 admin_page07r2.py prep_admin07r2.ps1'.split():
    scan(file,(X/file).read_text(encoding='utf8'))