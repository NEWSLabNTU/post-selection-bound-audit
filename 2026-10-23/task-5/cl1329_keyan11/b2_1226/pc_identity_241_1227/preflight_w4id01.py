from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_WOMD_FIRST_ID_241_20261227.md','1ef4ca4fc18c7b98cefce59a918c163a22f4e6d7f1f1d1b19784e600cb867106','bf77a18b00d9e2b874d374cd5c6ea2eb18bbd4aa458b5cc41f7c41ff9886ed12')
import re
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked_bytes(k):
    path,h=pins[k]
    ck('present '+k+' '+str(path.relative_to(T)),path.is_file(),True)
    b=path.read_bytes()
    ck(k+' sha',hashlib.sha256(b).hexdigest(),h)
    return b

prev=checked_bytes("C1808").decode("utf-8-sig").splitlines()
for s in prev:
    if s.startswith(('C07 | sha | ','C09 | sha | ')):
        k,_,p,h=s.split(' | ')
        pins[k]=(T/p[3:],h)
def admin(k,filename):
    ck(k+' local reference',pins[k][0],T/'cl1329_keyan11/b2_1226'/filename)
    return checked_bytes(k).decode('utf-8-sig').splitlines()

import ast,json
p=D/'request_w4id01.sh'
pin='23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e'
def body():
    b=p.read_bytes()
    ck('request',hashlib.sha256(b).hexdigest(),pin)
    print('bytes',len(b))
    return b.decode('ascii')
s=body()
ck('LF only',chr(13) in s,False)
ck('first',s.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit 71')
ck('exec',s.splitlines()[3],"exec /usr/bin/python3 -IBS - 2>/dev/null <<'W4ID_PY'")
ck('last',s.splitlines()[-1],'W4ID_PY')
# Static literal guard patterns, no invocation or import of the wrapper or request.
wrapper=checked_bytes('C1925').decode('utf8')
for node in ast.parse(wrapper).body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('DENY','RM'):
        ck('wrapper static '+node.targets[0].id,re.findall(ast.literal_eval(node.value.args[0]),s),[])
obj=ast.parse(chr(10).join(s.splitlines()[4:-1]))
lits={a.targets[0].id:ast.literal_eval(a.value) for a in obj.body if isinstance(a,ast.Assign)}
ck('order',lits['ORDER'],'W4ID241_1227_01')
targets=lits['TARGETS']
ck('tags',[x[0] for x in targets],['A1','A2','A3','A4','A5','AC','N1','N2','N3'])
ck('paths unique',len(set(x[1] for x in targets)),9)
old=checked_bytes('C1855').decode('utf-8-sig').splitlines()
for ln in old:
    if ln.startswith(('C19 | sha | ','C25 | sha | ','C13098 | sha | ')):
        k,_,rel,h=ln.split(' | ')
        pins[k]=(T/rel[3:],h)
code=checked_bytes('C19').decode('utf-8-sig').splitlines()
checked_bytes('C25')
writers=checked_bytes('C13098').decode('utf-8-sig').splitlines()
rows=admin('C09','look_i5_01_call01.txt')
for i,sd in [(112,'20261006'),(114,'20261007'),(116,'20261008')]:
    row=rows[i-1]
    at=row.index('{')
    ck('capture '+sd,row[:at].strip(),'== AB capture '+sd)
    cap=json.loads(row[at:])
    for item,k in zip(targets[:2],['entry','environment']):
        ck(sd+' '+k,tuple(item[1:]),(cap[k],cap[k+'_sha256']))
string=lambda line:re.search("'([^']*)'",line).group(1)
digest=lambda i:re.search(r"[0-9a-f]{64}",code[i-1]).group(0)
ab=code[116].split("'AutoBot': '")[1].split("'")[0]
ndp=code[114].split("'NDPNet': '")[1].split("'")[0]+string(code[113])
for dest,root,member,idx in [(2,ab,'features.py',124),(3,ab,'cl240_core.py',122),(4,ab,'cl243_core.py',118),(5,ab,'cl298_core.py',0),(6,ndp,'cl240_core.py',120),(7,ndp,'cl243_core.py',118),(8,ndp,'cl259_core.py',119)]:
    ck(targets[dest][0],tuple(targets[dest][1:]),(root+'/'+member,digest(idx) if idx else pins['C25'][1]))
    if member=='features.py':ck('static source','/features.py' in code[122],True)
    elif root==ndp:ck('software member '+member,'cl298/'+member in writers[33],True)
ck('AB deployed comparison L75','AutoBot' in prev[74] and '同摘要' in prev[74],True)
ck('script unchanged',body()==s,True)
print('Static comparison only. No research program executed. No server contact.')
