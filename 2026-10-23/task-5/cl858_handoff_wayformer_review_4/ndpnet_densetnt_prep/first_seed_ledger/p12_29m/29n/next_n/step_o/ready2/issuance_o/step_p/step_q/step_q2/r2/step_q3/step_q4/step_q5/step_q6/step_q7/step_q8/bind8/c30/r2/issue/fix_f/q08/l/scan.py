from pathlib import Path
import sys,json,re
D=Path(__file__).resolve().parent
def audit(n,s):
    names=set(re.findall(r'[\w$.-]+\.(?:py|ps1|tsv|jsonl?|diff|txt|md|sh)\b',s,re.I))
    ops=set(re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',s))
    print(n,sorted(ops),sorted(names))
count=0
for i,r in enumerate(open(sys.argv[1],'rb'),1):
    if i<17332:continue
    p=json.loads(r).get('payload',{})
    if p.get('type')=='custom_tool_call' and p.get('name')=='exec':
        count+=1
        audit(i,p['input'])
print('own thread through',i,'calls',count)
for n in ('origin_k.py','make_k.py','check_k.py','service_q3.py'):
    audit(n,(D.parent/'q09/list_k'/n).read_text(encoding='utf8'))
for n in ('build.py','prep.py','check.py','custody10.py','stage10.ps1','projection10.ps1','hold10.ps1','c/pack10.py','c/join10.py','c/dispatch10.ps1','c/foreground10.py'):
    audit(n,(D/n).read_text(encoding='utf8'))
