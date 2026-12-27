from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
d={"C1600":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64"],"C1601":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"]}
p,h=d['C1601']
f,a=d['C1600']
ck('adjacent', (root/p).is_file(),True)
b=(root/p).read_bytes()
ck('receipt SHA',sha(b),h)
lines=b.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('bound',lines[1],'draft sha256 after fill: '+a)
ck('document exists',(root/f).is_file(),True)
raw=(root/f).read_bytes()
ck('document',sha(raw),a)
for i,v in enumerate(raw.decode('utf-8-sig').splitlines(),1):say(i,v)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
