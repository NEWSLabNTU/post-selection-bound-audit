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
    if i<13727:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 13727 through',i,'calls',count)
for file in 'build07.py check_obs.ps1 check07.py custody07.py fresh_parent.py hold07.ps1 launch07.py launch07h.py observe06.sh prepare07.py read06.ps1 rev07.py size07.py stage07.ps1 tree_test.py tree07.part'.split():
    scan(file,(X/file).read_text(encoding='utf8'))
for file in 'join07.py join07h.py dispatch07.ps1 dispatch07h.ps1 pack07.py pack07h.py foreground07.py foreground07h.py'.split():
    scan(file,(W/file).read_text(encoding='utf8'))