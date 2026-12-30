from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[14]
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
import types,sys,json,ast,zlib
def module(name,p,raw):
    m=types.ModuleType(name)
    m.__file__=str(p)
    exec(compile(raw,str(p),'exec',dont_inherit=True),vars(m))
    return m
def output(name,b):
    with (D/name).open('xb') as f:f.write(b)
    eq(name,h((D/name).read_bytes()),h(b))
    print('size',name,len(b))
z=D/'records/zero4.txt'
read(z,'0a8433664f1683843f41249feeb83bdcccea41505a0d43029e9621d0fd9ccf48')
eq('zero',z.read_text(encoding='utf8').splitlines()[-1],'RESULT: PASS')
side=read(D/'side4.py','dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0')
Y=module('side4',D/'side4.py',side)
def reject(k,reason,fn):
    try:fn()
    except ValueError as e:v=str(e)
    else:v='accepted'
    eq(k,v,reason)
import inspect
def src(i):
    p=ref(z,i)
    return module(p.stem,p,p.read_bytes())
P,U,K,M,J=map(src,[1606,7310,1575,7406,6714])
raw=read(D/'owner4.py','40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7')
Q=module('owner4',D/'owner4.py',raw)
folder=D/'records/local'/Y.SIDE.name
side_receipt=json.loads(read(D/'side_expected.json','5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c'))
S,files=Y.service(folder,side_receipt)
trust=('/fixture/admin/view',h(b'view'),'fixture')
pair={n:('fixture '+n).encode() for n in K.PAIR}
original={'entry_n.py':b'import sys\n','issuer_n.py':b'# sample\n','keeper_n.py':b'# second\n'}
class Assembly:
    def build(self,b,p):
        assert h(b)==p
        return dict(original)
class Bound:
    def assemble_private(self,p,*t):
        assert t==trust and p==h(original['issuer_n.py'])
        return dict(original)
    def render(self,*t):return original['issuer_n.py']
class FixtureKit:
    PAIR,THREE=K.PAIR,K.THREE
    digest=staticmethod(K.digest)
    pack=staticmethod(K.pack)
    compose=staticmethod(K.compose)
    terms_ok=staticmethod(K.terms_ok)
    @staticmethod
    def slots(bill):return K.slots(bill)
    @staticmethod
    def originals(loader):return {k:h(b) for k,b in pair.items()}
class FixtureControl:
    @staticmethod
    def scope(*a):return True
    @staticmethod
    def Bound(*a):return Bound()
    CLIENT='fixture'
bill=ref(ref(z,7542),1211).read_bytes()
names=K.slots(bill)
A1,C1=S.augment(Assembly(),Bound(),trust)
expected,issuer_pin,caps=U.independent(P,FixtureKit,C1,A1,bill=bill,loader=b'',original_sizes={n:len(b) for n,b in pair.items()},trust=trust)
s2,A2,C2=Q.connect(Y,FixtureControl,Assembly(),folder=folder,side_receipt=side_receipt,client_bytes=b'',parent_bytes=b'',trust=trust)
def project(fields=expected,limits=caps,source=pair):
    return Q.project(U,P,J,FixtureKit,FixtureControl,C2,g={'epoch':'fixture'},witness={},terms={},
        last_check_ns=1,bill=bill,trust=trust,grant_bytes=b'view',grant_cap=4,issuer_pin=issuer_pin,
        pair=source,loader=b'',independent_fields=fields,caps=limits)
built,fields=project()
prefix=S.prefix(files['worker_q3.py'],trust)
goal={**original,'entry_n.py':prefix+original['entry_n.py']}
eq('derived standalone',built==goal,True)
eq('all positions',fields=={names[k]:(h(b),len(b),len(b)) for k,b in {**goal,**pair}.items()},True)
k=names['entry_n.py']
pin,n,cap=fields[k]
route=('/fixture/root/'+k,pin)
entry=goal['entry_n.py']
def check(r=route,e=entry):Q.check_pair(names,'/fixture/root',r,route,fields,e)
check()
reject('one byte','installed-entry',lambda:check(e=entry[:-1]+b'!'))
reject('one pair','entry-pair',lambda:check(r=(route[0],'0'*64)))
reject('length','version',lambda:project(fields={**expected,k:(pin,n-1)}))
reject('cap','cap',lambda:project(limits={**caps,k:cap-1}))
reject('slot','inventory',lambda:project(fields={v:t for v,t in expected.items() if v!=k}))
reject('original','version',lambda:project(source={**pair,'landing_pin.py':b'changed'}))
eq('three names',len(Q.paths(S,trust,'/fixture/run')),3)
reject('inside attempt','attempt',lambda:Q.paths(S,trust,'/fixture/admin'))
for reflected,goal in [(False,(8388608+45056+17,9)),(True,(8388608+17,5))]:
    eq('extra',Q.extra(Y,S,files,4096,side_reflected=reflected,other=(17,2)),goal)
reject('unknown','other',lambda:Q.extra(Y,S,files,4096,side_reflected=True,other=None))
rows=dict(other_control=(128<<20,0,256,0),other_private=(64<<20,0,128,0))
Q.limits(rows)
reject('limit','ceiling',lambda:Q.limits(dict(rows,other_private=(64<<20,0,129,0))))
call,=[node for node in ast.walk(ast.parse(raw)) if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=='start']
args={k.arg:None for k in call.keywords}
eq('one service',ast.unparse(call.func),'S.start')
eq('named arguments',tuple(args),tuple(inspect.signature(S.start).parameters))
inspect.signature(S.start).bind(**args)
args.pop('terms')
try:inspect.signature(S.start).bind(**args)
except TypeError:missing=True
else:missing=False
eq('missing parameter rejected',missing,True)
F=module('phase',D.parent/'phase.py',read(D.parent/'phase.py','df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b'))
Z=F.load(files['deploy_q2.py'],F.ZPIN,'deploy_q2')
F.receipt(Z,json.loads(ref(z,7912).read_bytes()))
eq('runtime identity',F.BASE==Y.BASE and S.DEPLOY==F.ZPIN,True)
print('RESULT: PASS')
