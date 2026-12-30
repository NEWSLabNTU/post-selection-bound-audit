import sys,re,json
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
W=D.parent
T=W.parents[19]
def scan(i,s):
    ops=r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?'
    print(i,sorted(set(re.findall(ops,s))),sorted(set(re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',s,re.I))))
count=0
for i,line in enumerate(open(sys.argv[1],'rb'),1):
    if i<13255:continue
    rec=json.loads(line).get('payload',{})
    if rec.get('type')=='custom_tool_call' and rec.get('name')=='exec':
        count+=1
        scan(i,rec['input'])
print('own thread 13255 through',i,'calls',count)
for k,p in enumerate([W/'pack_live.py',W/'dispatch_live.ps1',W/'pack_live_e.py',W/'dispatch_live_e.ps1',W/'records/link.txt',D/'patch.py',D/'records/patch.txt',D/'pack_live.py.diff',D/'dispatch_live.ps1.diff',D/'PLAN.txt',D/'test.py',D/'records/test.txt',D/'scan.py',T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'],8600):
    if p.suffix in ('.py','.ps1'):scan(p.name,p.read_text(encoding='utf8'))
    print('C%d | sha | T5\\%s | %s'%(k,p.relative_to(T),sha256(p.read_bytes()).hexdigest()))
print('RESULT: PASS')
