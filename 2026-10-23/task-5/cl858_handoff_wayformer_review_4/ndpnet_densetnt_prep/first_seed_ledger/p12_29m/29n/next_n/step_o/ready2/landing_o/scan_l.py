from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[8]
O=T/'cl_mainline_coord_resume_20261226/takeover'
def txt(p):return p.read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scan(k,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print('cmd',k,sorted(set(verbs)),'paths/tokens',sorted(set(files)))
prefix=json.loads(txt(D/'records/prefix.json'))
a=[]
for r in txt(D/'records/c0.jsonl').splitlines():
    i,e,s=json.loads(r)
    a.append((i,e))
    scan(i,prefix+s)
print('exits observed',a,'expected 1-10 zero')
assert a==[(i,0) for i in range(1,11)]
paths=[O/'PRIMARY_HANDOFF_BOUNDARIES_29O.md',O/'CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt']+[D/n for n in 'zero_l.ps1 records/zero_l.txt PLAN_L.txt first_use.py check_l.py records/check_l.txt records/prefix.json records/c0.jsonl records/register.txt scan_l.py'.split()]
for i,p in enumerate(paths,1550):
    if p.suffix in ('.py','.ps1'):scan(p.name,txt(p))
    print('C%d | sha | T5\\%s | %s'%(i,p.relative_to(T),digest(p)))
for p in (paths[3],paths[7]):
    eq=txt(p).splitlines()[-1]
    print(p.name,eq,'expected RESULT: PASS')
    assert eq=='RESULT: PASS'
for x in txt(paths[3]).splitlines():
    if re.match(r'^C\d+ \| sha \| ',x):print(x)
for doc,ids in ((D.parents[1]/'preflight/HANDOFF_NDP_PREFLIGHT_29O.md',[709,711]),(D.parent/'records/pin_parent.txt',[1536,1537])):
    for i in ids:
        x,=[row for row in txt(doc).splitlines() if row.startswith('C%d | sha | '%i)]
        _,_,path,h=x.split(' | ')
        actual=digest(T/path[3:])
        print(i,actual,'expected',h)
        assert actual==h
        print(x)
print('RESULT: PASS')
