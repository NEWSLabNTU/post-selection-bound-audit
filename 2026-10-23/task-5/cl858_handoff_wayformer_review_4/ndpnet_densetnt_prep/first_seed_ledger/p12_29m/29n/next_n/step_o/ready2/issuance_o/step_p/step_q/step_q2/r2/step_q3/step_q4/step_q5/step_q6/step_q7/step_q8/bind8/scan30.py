import re,sys,json
from pathlib import Path
from hashlib import sha256
W=Path(__file__).resolve().parent
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def h(b):return sha256(b).hexdigest()
def scan(n,b):
    ops=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|rename-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',b)
    files=re.findall(r'[\w$.-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b',b,re.I)
    print(n,sorted(set(ops)),sorted(set(files)))
i=0
for n,s in enumerate(open(sys.argv[1],'rb'),1):
    if n<12309:continue
    x=json.loads(s).get('payload',{})
    if x.get('type')=='custom_tool_call' and x.get('name')=='exec':
        i+=1
        scan(n,x['input'])
print('own thread lines 12309 through',n,'actual calls',i)
def record(n,p):
    print('C%d | sha | T5\\%s | %s'%(n,p.relative_to(T),h(p.read_bytes())))
for n,p in enumerate('NDP_REVIEW_AND_WITNESS_30A.md CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt ND_BOOK_30A.md CLAIMS_ND_BOOK_30A.txt'.split(),8400):record(n,A/p)
for n,f in enumerate('PLAN30.txt extension.txt build30.py delta30.diff records/build30.txt join30.py pack30.py dispatch30.ps1 check30.py records/check30.txt desk.txt renew.py renew.diff records/renew.txt ordinary30a.json join30a.py pack30a.py dispatch30a.ps1 binding.txt link.py link.diff records/link.txt join_live.py pack_live.py dispatch_live.ps1 LIVE_PLAN.txt accept.py records/accept.txt parse.ps1 records/parse.txt CALL_LIVE.txt scan30.py'.split(),8404):
    p=W/f
    if p.suffix in ['.py','.ps1']:scan(f,p.read_text(encoding='utf8'))
    record(n,p)
for name,ids in [('NDP_REVIEW_AND_WITNESS_30A.md',{7012,7013,7909,7910,7946,7977,7978,7979,7980,7981,*range(8133,8144)}),('ND_BOOK_30A.md',{7912,7913,7914,7918,7919,7920})]:
    for line in (A/name).read_text(encoding='utf-8-sig').splitlines():
        if re.match('^C[0-9]+ [|] sha ',line):
            k,_,path,pin=line.split(' | ')
            if int(k[1:]) in ids:
                assert h((T/path[3:]).read_bytes())==pin
                print(line)
record(8436,W.parent.parent.parent/'foreground6_r3.py')
record(8437,W.parent/'local8.json')
record(8438,W.parent/'CALL8.txt')
print('RESULT: PASS')
