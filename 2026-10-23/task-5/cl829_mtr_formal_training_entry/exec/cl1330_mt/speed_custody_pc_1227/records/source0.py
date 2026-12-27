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
doc=root/r'cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md'
claims=root/r'cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt'
dp='45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d'
cp='2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0'

d=doc.read_bytes()
ck('dispatch',sha(d),dp)
ck('claims',sha(claims.read_bytes()),cp)
refs={}
for v in d.decode('utf-8-sig').splitlines()[24:71]:
    k,role,path,h=v.split(' | ')
    if role!='sha' or not path.startswith('T5\\') or '..' in Path(path).parts or Path(path[3:]).is_absolute():raise SystemExit('unknown path')
    refs[k]=(root/path[3:],h)
def known(k):
    f,h=refs[k]
    x=f.read_bytes()
    ck(k+' '+str(f),sha(x),h)
    return x

ck('first check',sha((rec/'step0_custody.txt').read_bytes()),'bbcef22289a51f045fcf99b659697dd7d500896b0b2d79180b2a0925ac85073c')
ck('bindings',len(refs),47)
raw={k:known(k) for k in refs}
for c,a in [('C1200','C1201'),('C1211','C1212'),('C337','C1207'),('C617','C1208'),('C315','C1209'),('C680','C681'),('C700','C701'),('C721','C722'),('C820','C821')]:
    x=raw[a].decode('utf-8-sig').splitlines()
    ck(a+' last',x[-1],'RESULT: PASS')
    ck(a+' references '+c,raw[c] is not None and any(refs[c][1] in v for v in x if v.startswith('draft sha256 after fill: ')),True)
m=json.loads(raw['C1210'])
ck('previous ticket', (m['n'],m['host'],m['rc']),(12746,'10.4.42.241',0))
for k in ['C560','C1200','C820']:
    for i,line in enumerate(raw[k].decode('utf-8-sig').splitlines(),1):
        if line.startswith(chr(96)*3+'claims'):break
        say(k,i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
