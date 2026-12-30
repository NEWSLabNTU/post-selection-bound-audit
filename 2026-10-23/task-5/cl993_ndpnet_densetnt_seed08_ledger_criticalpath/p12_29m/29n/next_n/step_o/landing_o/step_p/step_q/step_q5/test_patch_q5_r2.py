"""No site or protected file. Pre-registered error paths exercise the changed nodes only."""
import ast,io,hashlib,sys,json,types
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[8]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def sha(b):return hashlib.sha256(b).hexdigest()
n=0
def eq(k,l,r):
    global n
    n+=1
    print(k,'observed=',l,'expected=',r)
    if type(l)!=type(r) or l!=r:raise ValueError(k)
def get(p,h,role):
    b=p.read_bytes()
    eq(role,p.resolve()==p and sha(b)==h,True)
    return b
def paper(p,h,q,z):
    r=get(q,z,q.name).decode('utf-8-sig').splitlines()
    eq(q.name+' result',r[-1],'RESULT: PASS')
    eq('recorded after fill',r[1]=='draft sha256 after fill: '+h,True)
    return get(p,h,p.name)
auth={"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7649":["cl_mainline_coord_resume_20261226/takeover/DT_STOP_LOCATE_29Q_r2.md","cb4dd5cc0a27855378c406a693a9607868996c3a05b57cd90bed09aea51035f7"],"C7650":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_STOP_LOCATE_29Q_r2.txt","1ea0307e57c8fba206210ed583eebd8beb89fd708b97e304c34b9eb9a1349fef"],"C7554":["cl_mainline_coord_resume_20261226/takeover/DT_CONTROL_ONCE_29Q_r4.md","81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf"],"C7555":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_CONTROL_ONCE_29Q_r4.txt","51b220d2e473390533d9ea7aa9c6b5558a7e810eb2644f7bd758834175567cf3"]}
doc=paper(A/'P12_CALL_FIX_29Q5.md','6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce',A/'CLAIMS_P12_CALL_FIX_29Q5.txt','3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29')
for k in ('C7012','C7013','C7014'):get(T/auth[k][0],auth[k][1],k)
for k,v in [('C7554','C7555'),('C7649','C7650')]:
    paper(T/auth[k][0],auth[k][1],T/auth[v][0],auth[v][1])
get(Path(__file__),sys.argv[1],'self')
get(D/'PLAN_Q5.txt','e49c085b4e28814a22edabdb4f62cd6c6afe9c648646aa10d4642ad2f43623d7','plan')
get(D/'patch_q5.py','98d180010c1ead5f87fe1481f16fe5916b0ff91e35c9ad5a5b5762fa716dbf52','patch')
sys.path.insert(0,str(D))
import patch_q5 as patch
src=get(D.parents[4]/'launch_dense.py',patch.ORIGINAL,'original entry')
new=patch.new(src)
eq('exact original restored',patch.restore(new)==src,True)
eq('AST original restored',ast.dump(ast.parse(patch.restore(new)))==ast.dump(ast.parse(src)),True)
try:patch.new(src[:-1]+bytes([src[-1]^1]))
except ValueError as e:err=str(e)
else:err=None
eq('one altered bit',err,'base')
tree=ast.parse(new,feature_version=(3,10))
defs=ast.parse(patch.EXTRA)
node=ast.parse('class Keep:\n'+patch.BODY).body[0].body[0]
eq('AST only failure body',ast.dump(node)==ast.dump(next(x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef) and x.name=='failed')),True)
defs.body.append(node)
class Object(types.SimpleNamespace):pass
def unique():pass
def room():pass
def drive():raise ValueError('working-set')
def metadata():raise FileNotFoundError('not released to the client')
def fetch():raise ValueError('not released to the client')
def secret():raise KeyError('not released to the client')
def unknown():raise ArithmeticError('not released to the client')
marker={}
def put(k,v):
    if k!='failed' or marker:raise ValueError('duplicated')
    marker[k]=v
def read(name):
    if name!=Path('failed'):raise ValueError('slot')
    return marker[name.name]
env=dict(sys=sys,room=room,Keeper=Object(reconcile=unique),put=put,get=read,SLOT=Path('.'))
exec(compile(defs,'<failure-only>','exec'),env)
worker=Object(r=Object(a=Object(metadata=metadata),budget_joint=Object(usable=unique),_fetch=fetch,
    core=Object(assemble=unique,shared_axis=unique,header=unique,product=unique)),
    b=Object(drive=drive,derive=unique),lease='private-example',observer=Object(bad=False))
parent=Object(held=True,digest='private-example')
def test(fn,bad):
    marker.clear()
    worker.observer.bad=bad
    try:fn()
    except BaseException:env['failed'](worker)
    return env['_failure_notice'](parent)
for f,k in [(drive,('read-setup','input-limit')),(metadata,('metadata','os')),(fetch,('fetch','unknown')),
           (secret,('read','structure')),(unknown,('read','unknown'))]:
    eq('case '+f.__name__,test(f,False),dict(phase=k[0],category=k[1]))
eq('guard override',test(fetch,True),dict(phase='fetch',category='guard'))
marker['failed']['lease']='other'
eq('different lease',env['_failure_notice'](parent),dict(phase='supervisor',category='unverified'))
marker['failed']['lease']=parent.digest
for k in ('phase','category','additional'):
    prior=marker['failed'].copy()
    marker['failed'][k]='not allowed'
    eq('foreign '+k,env['_failure_notice'](parent),dict(phase='supervisor',category='unverified'))
    marker['failed']=prior
parent.held=False
eq('unclaimed parent',env['_failure_notice'](parent),dict(phase='supervisor',category='unclaimed'))
parent.held=True
def signal(obj):raise RuntimeError('private content')
def exercise(fn):
    buffer=io.BytesIO()
    context=dict(mt=Object(supervise=fn),Parent=lambda *_:parent,argv=[None,'private'],o=object(),
        raw=lambda d:json.dumps(d,sort_keys=True,separators=(',',':')).encode(),sys=Object(stderr=Object(buffer=buffer)),
        _failure_notice=env['_failure_notice'])
    wrap='def invoke():\n    if True:\n'+patch.SUPER+'        return receipt\n'
    exec(compile(wrap,'<first-stop>','exec'),context)
    try:z=context['invoke']()
    except RuntimeError:z='propagated'
    return z,buffer.getvalue()
eq('success unchanged',exercise(lambda _:42),(42,b''))
eq('first stop not converted',exercise(signal),('propagated',b'{"category":"guard","phase":"fetch"}\n'))
eq('after',sha(Path(__file__).read_bytes())==sys.argv[1],True)
print('NEW-FOCUS PASS',n,'no site or research data')