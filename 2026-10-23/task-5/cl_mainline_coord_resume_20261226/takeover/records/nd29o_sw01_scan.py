from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
O=T/'cl_mainline_coord_resume_20261226/takeover'
def txt(p):return p.read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scan(k,c):
    verbs=re.findall(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|write_text|write_bytes|CreateDirectory|>>?',c)
    files=re.findall(r'[\w$./\\-]+\.(?:md|txt|py|ps1|tsv|sh|jsonl?|diff)\b|\$pins\[\d+\]',c,re.I)
    print('cmd',k,sorted(set(verbs)),'paths/tokens',sorted(set(files)))
d=json.loads(txt(D/'nd29o_sw01_commands.json'))
for k,e,row in d['entries']:
    scan(k,d['prefix']+row)
    print('exit',k,'observed',e,'expected 0')
    assert e==0
scan('zero',txt(D/'nd29o_sw01_zero.ps1'))
r=d['terminal']
print('entries observed',len(d['entries']),'expected 6')
assert len(d['entries'])==6
print('PowerShell observed',r['exit_code'],'expected 0')
assert r['exit_code']==0
out=r['output'].splitlines()
print('entry observed',out[1],'expected dispatch-returned last=0')
assert out[1]=='dispatch-returned last=0'
print('entry after observed',out[-1].lower(),'expected 88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8')
assert out[-1].lower()=='88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8'
for field in ['slot-0001-free','request-exact','post-identity','request-after','wrapper-after','held-chain-stable']:
    x=field+' observed=True expected=True'
    print(field,'observed',x in out,'expected True')
    assert x in out
print('interval',out[0],out[2])
print('RESULT: PASS')
