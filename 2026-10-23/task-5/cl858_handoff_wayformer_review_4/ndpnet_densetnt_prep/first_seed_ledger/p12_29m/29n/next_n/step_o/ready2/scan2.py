from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
O=T/'cl_mainline_coord_resume_20261226/takeover'
def txt(p):return p.read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scan(k,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print('cmd',k,sorted(set(verbs)),'paths/tokens',sorted(set(files)))
prefix=json.loads(txt(D/'records/prefix.json'))
rows=[]
for j in range(2):
    for raw in txt(D/f'records/cmd{j}.jsonl').splitlines():
        i,e,b=json.loads(raw)
        rows.append((i,e))
        scan(i,prefix+b)
print('commands',len(rows),'expected 24','errors',[i for i,e in rows if e],'expected []')
assert rows==[(i,0) for i in range(1,25)]
paths=[O/'P12_PRIVATE_CONTROL_READY_29O.md',O/'CLAIMS_P12_PRIVATE_CONTROL_READY_29O.txt']+[D/n for n in 'zero2.ps1 records/zero2.txt RECEIPT_ND_SW01.md CLAIMS_RECEIPT_ND_SW01.txt PLAN2.txt join2.py check2.py records/check2.txt scan2.py records/register.txt records/prefix.json records/cmd0.jsonl records/cmd1.jsonl'.split()]
for p in paths:
    if p.suffix in ('.py','.ps1'):scan(p.name,txt(p))
for n,p in enumerate(paths,1510):print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),digest(p)))
for p in (paths[3],paths[9]):
    end=txt(p).splitlines()[-1]
    print(p.name,end,'expected RESULT: PASS')
    assert end=='RESULT: PASS'
    for row in txt(p).splitlines():
        if re.match(r'^C\d+ \| sha \| ',row):print(row)
print('RESULT: PASS')
