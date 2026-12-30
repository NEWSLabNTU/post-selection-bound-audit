from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[15]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def read(p,pin):
    raw=p.read_bytes()
    eq(p.name,h(raw),pin)
    return raw
def pair(p,q):
    text=q.read_text(encoding='utf-8-sig').splitlines()
    eq(q.name,text[-1],'RESULT: PASS')
    eq('filled',text[1],'draft sha256 after fill: '+h(p.read_bytes()))
def ref(p,i):
    r,=[l for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith('C%d | sha | '%i)]
    _,_,name,pin=r.split(' | ')
    x=T/name[3:]
    read(x,pin)
    print(r)
    return x
import datetime,types,sys,io,contextlib,json
A=T/'cl_mainline_coord_resume_20261226/takeover'
import ast,inspect
z=D/'records/test5.txt'
read(z,'321a0c2f0131c6dca3214954f72dc48278e65e6f00bacae38730d1840bcd71dd')
md=ref(z,7712)
first=D.parents[7]/'landing_o/HANDOFF_FIRST_USE.md'
read(first,'8a296ebc388a60bb3a8741d545592869c8a88edbd68df4a9d8d2cd77c8c1f0db')
read(D/'PORT_PLAN5.txt','78c0589f172a0b119bd255f844a2ade8ad69b1cfac9c1682877e2239b45523c2')
program=read(D/'port5.py','66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252')
paths={'N':ref(first,709),'H':ref(first,1555),'J':ref(md,6714),'K':ref(md,1575),
       'U':ref(md,7310),'M':ref(md,7406),'Q':ref(z,7717)}
ref(first,1249)
ref(md,7308)
ref(md,1606)
ref(md,7595)
for call in ast.walk(ast.parse(program)):
    if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Attribute):continue
    letter=call.func.value.id
    if letter not in paths:continue
    fn,=[f for f in ast.parse(paths[letter].read_bytes()).body if isinstance(f,ast.FunctionDef) and f.name==call.func.attr]
    eq(letter+'.'+fn.name,(len(call.args),sorted(k.arg for k in call.keywords)),
        (len(fn.args.args),sorted(n.arg for n in fn.args.kwonlyargs)))
X=types.ModuleType('port5')
exec(compile(program,'port5.py','exec'),vars(X))
def deny(tag,fn):
    try:fn()
    except ValueError as e:v=str(e)
    else:v='accepted'
    eq(tag,v,tag)
log=[]
roles=tuple(range(9))
parents={i:(i,i+1) for i in roles}
files={i:i for i in roles}
listed=dict(epoch='same',files=files,proofs=files)
class Original:
    ROLES=roles
    def pair(a,b,c,d):
        eq('pair inputs',(a,b,c,d),(b'r',b'l',1,2))
        log.append('pair')
        return 3
    def project(J,**kw):
        eq('pair return',kw['paired'],3)
        log.append('project')
        return [kw['metadata'](i,i) for i in roles]
    def held_stat(p,r,path):
        assert p is parents and r==path
        log.append(r)
        return p[r][1]
    def compare(*a):log.append('compare')
    def scope(*a):log.append('scope')
    def terms_ok(*a):log.append('terms')
def meta(p,l):
    return X.evidence(Original,Original,Original,ref_blob=b'r',landing_blob=b'l',landing_pin=1,
        reference=2,locks={},listed=l,parents=p,epoch='same')
deny('coverage',lambda:meta({},listed))
deny('coverage',lambda:meta(parents,dict(listed,proofs={})))
eq('ordered',meta(parents,listed),list(range(1,10)))
eq('one pass',log,['pair','project',*roles])
def before(epoch,observer):
    X.current(Original,Original,Original,Original,g=dict(epoch=epoch,observer=observer),
        witness=dict(epoch='same',observer=1),terms={},trust=(1,2,'same'),
        last_check_ns=1,grant_bytes=b'',grant_cap=1)
deny('epoch',lambda:before('other',1))
deny('observer',lambda:before('same',2))
before('same',1)
eq('ready order',log[-3:],['compare','scope','terms'])
class Model:
    def slots(b):return dict(zip(['issuer_n.py','b','c','d','e'],range(5)))
    def connect(*a,**k):return 1,2,3
    def independent(P,K,C,A,**kw):
        assert (C,A)==(3,2)
        return {i:('synthetic',i+1) for i in range(5)},'synthetic',{i:i+1 for i in range(5)}
    def project(*a,**kw):return kw['independent_fields'],kw['caps']
params=dict(folder=None,side_receipt=None,client_bytes=None,parent_bytes=None,trust=None,bill=None,loader=None)
reviewed=X.presign(*([Model]*7),**params,original_sizes={})
def match(r):
    return X.match(*([Model]*8),**params,pair={},g={},witness={},terms={},last_check_ns=1,
                   grant_bytes=b'',grant_cap=1,reviewed=r)
eq('handoff',match(reviewed)==(reviewed[0],reviewed[2]),True)
deny('length',lambda:match((*reviewed[:2],{**reviewed[2],0:2})))
print('RESULT: PASS')
