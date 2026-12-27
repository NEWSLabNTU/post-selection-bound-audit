from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

dirname=root/'cl_mainline_coord_resume_20261226'/'takeover'
name='PREP_SPEED_SOURCE_PC_20261227_r2'
doc=dirname/(name+'.md')
claims=dirname/('CLAIMS_'+name+'.txt')
target='e46131064c6865cab8abafde652634cd9a5b2ac7a7e55efa5368c9309d8ce9ba'
ck('claims present',claims.is_file(),True)
b=claims.read_bytes()
ck('claims hash',sha(b),'0532c2b7ff9fb60121147d3c04500969853834791470a86eca05df15b33d2361')
q=b.decode('utf-8-sig').splitlines()
ck('last',q[-1],'RESULT: PASS')
ck('filled',[v for v in q if v.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+target])
p=doc.read_bytes()
ck('dispatch',sha(p),target)
for k,v in enumerate(p.decode('utf-8-sig').splitlines(),1): say(k,v)
ck('after',sha(src.read_bytes()),sys.argv[1])
