"""Local ordinary imports, malformed frames and invented journal words. No data source."""
from pathlib import Path
from hashlib import sha256
import sys,json,ast,datetime,contextlib,io
D=Path(__file__).resolve().parent
T=D.parents[8]
P=D/'work'
n=0
def sha(b):return sha256(b).hexdigest()
def eq(name,a,b):
    global n
    n+=1
    print(name,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(name)
def reject(name,call,why):
    try:call()
    except ValueError as exc:code=exc.args[0] if exc.args==(why,) else 'unexpected'
    else:code='accepted'
    eq(name,code,why)
def source(p,h):
    b=p.read_bytes()
    eq('frozen '+p.name,p.resolve()==p and sha(b)==h,True)
    return b
source(Path(__file__),sys.argv[1])
source(D/'CHECK_JOIN_Q5.txt','42083e68cd792faf8afb3e47fdc6d31cca96da98753e0b639d7774271abfc465')
u=json.loads(source(D/'records/control.json','fa40f1ab8277d154a8173ab45e3271b8c8d9058848ed353009a38a408ad737b7'))
v=json.loads(source(D/'records/software.json','2ead6c5ce498fcbca90bd1654bfef45c5fed113b5120bf932fe88b352e9746db'))
catalog=json.loads(source(D/'SOURCES_Q5.json','ffb8873896921a4b8e1fe644f46588a3729e498cb6fbc4dc93439f339b89c8f6'))
a=u['files']
eq('role count',len(a),27)
code={k:source(P/rel,h) for k,(rel,h) in a.items()}
def src(k):return P/a[k][0]
def old(k):
    path,h=catalog[k]
    return source(T/path,h)
def block(s,key):
    return next(p for p in ast.parse(s).body if isinstance(p,ast.FunctionDef) and p.name==key)
eq('all first version software unchanged',all(a[k]==r for k,r in v['files'].items()),True)
fixed=old('port_p.py')
for name in ('on_shift','_prepare','_binding','window'):
    eq('unchanged '+name,ast.dump(block(fixed,name))==ast.dump(block(code['port_p.py'],name)),True)
control=block(code['port_p.py'],'_locked')
special=[i for i,t in enumerate(control.body[-2].body) if isinstance(t,ast.Try) and
    any(getattr(h.name,'id',h.name)=='stopped' for h in t.handlers)]
eq('local hook count',len(special),1)
i=special[0]
end=control.body[-2].body[i]
eq('diagnostic branch',len(end.body)==1 and len(end.handlers)==1 and not end.orelse and not end.finalbody,True)
control.body[-2].body[i]=end.body[0]
eq('foreground AST after removing failure catch',ast.dump(control)==ast.dump(block(fixed,'_locked')),True)
eq('one original foreground call',sum(isinstance(t,ast.Call) and ast.unparse(t.func)=='subprocess.run'
   for t in ast.walk(ast.parse(code['port_p.py']))),1)
eq('no second executable in failure branch',not any(isinstance(t,ast.Call) and ast.unparse(t.func) in
      ('subprocess.run','on_shift','x.after','_locked','exec','eval') for t in ast.walk(end.handlers[0])),True)
sys.path.insert(0,str(src('binding_q.py').parent))
import binding_q as b,dt_terms_q as terms
p=b.port
j=p.j
br=p.dt.bridge
e=p.dt.e
sys.path.insert(0,str(src('issue_o_r2.py').parent))
import issue_o_r2 as sw
sw.z.flags()
eq('single journal',j is sw.j is br.j and p.z is sw.z,True)
eq('independent role binding',b.ENTRY==terms.ENTRY==a['port_p.py'][1] and b.FILES==terms.FILES==a['software_p.json'][1],True)
eq('fresh control',p.EXPECTED,('DenseTNT','control-supervise','P12_DT_29Q05','P12_DT_29Q_AUDIT05',2))
eq('fresh installation',(sw.z.KEY==j.key(1,v['attempt'],'software') and sw.ENTRY==v['contact'] and j.PIN==v['request']),True)
eq('12 roles',len(e.ROLES)==len(set(e.ROLES))==12,True)
eq('desk production entry',p.dt.r.ENTRY==a['launch_dense.py'][1] and
   Path(e.__file__)==src('launch_dense.py'),True)
template=p.dt.model()
expected=json.loads(old('REQUEST_DENSE_ENTRY_29N.json'))['template']
expected['entry']=a['launch_dense.py'][1]
eq('only entry changed in blank template',template==expected,True)
eq('still blank',template['grant'] is template['generation'] is template['interpreter'] is None,True)
reject('altered software',lambda:p.file(src('launch_dense.py'),catalog['launch_dense.py'][1]),'software')
eq('new root grammar',p.PAGE=='DT_CONTROL_ACCESS_Q5.md' and sw.DOC=='INSTALL_ACCESS_DT29Q5_r2.md',True)
empty={k:b'' for k in ['issued','registration','wait','retained','receipt']}
reject('no historical default',lambda:br.installation(**empty),'unbound-install')
# Plain strings and expired dates, never a signed order. No call to an issue or admission function.
tail='2001-01-01T00:00:00+08:00 2001-01-01T00:00:01+08:00'
def fixture(text):
    doc=('TEST ONLY - EXPIRED\n'+text+'\n').encode()
    proof=('TEST ONLY - EXPIRED\ndraft sha256 after fill: '+sha(doc)+'\nRESULT: PASS\n').encode()
    return dict(doc=doc,proof=proof,order_pin=sha(doc),proof_pin=sha(proof))
install='DT29Q5_SW_SLOT '+v['attempt']+' '+v['domain']+' 1 180 '+tail+'\nDenseTNT '+ ' '.join(
        [v['issuer'],v['contact'],j.BASE,j.PIN])
reject('old install key',lambda:b.bind_signed_install(**fixture(install.replace(v['attempt'],'P12_DT_INSTALL_29O01'))),'dispatch-bindings')
a1=fixture(install)
b.bind_signed_install(**a1)
eq('new dependency',br.ORDER==a1['order_pin'] and br.PROOF==a1['proof_pin'],True)
reject('no second binding',lambda:b.bind_signed_install(**a1),'single-binding')
def bounds(s):
    f=fixture(s+'\n'+b.CODE_LINE)
    return p.slot(dict(f,entry_pin=b.ENTRY,annex_pin='a'*64,ack_pin='b'*64,request_pin='c'*64))
phrase=b.SLOT_PREFIX+' '+tail
low,high=bounds(phrase)
eq('expired, correct format',high-low==10**9 and high<1100000000*10**9,True)
reject('old business key',lambda:bounds(phrase.replace('P12_DT_29Q05','P12_DT_29P01')),'business')
# Only parse a new two-field failure category. Never accept these as success evidence.
request=b'non-executable\n'
line=j.wire(dict(phase='fetch',category='guard'))+b'\n'
def idx(err=line,rc=1,command=request,stdout=b''):
    def row(num,ret,h,se,so):
        return j.win((json.dumps(dict(n=num,host=j.HOST,start='TEST',end='TEST',rc=ret,
            request_sha256=h,stdout_sha256=sha(so),stderr_sha256=sha(se)))+'\n').encode())
    return row(1,0,j.PIN,b'',b'')+row(2,rc,sha(command),err,stdout)
def frame(err=line,**options):
    return p._projection(idx(err,**options),err,request,0)
eq('only fields',frame(),('fetch','guard'))
eq('Windows wrapper',p._projection(idx(),j.win(line),request,0),('fetch','guard'))
reject('wrong operation',lambda:frame(command=b'x'),'binding')
reject('wrong exit',lambda:frame(rc=0),'sequence')
reject('outer failed',lambda:p._projection(idx(),line,request,1),'wrapper')
reject('stdout not empty',lambda:frame(stdout=b'x'),'binding')
reject('additional field',lambda:frame(j.wire(dict(phase='fetch',category='guard',field='x'))+b'\n'),'fields')
reject('unknown reason',lambda:frame(line.replace(b'guard',b'example')),'enum')
reject('unknown phase',lambda:frame(line.replace(b'fetch',b'example')),'enum')
reject('truncated',lambda:p._projection(idx(),line[:-1],request,0),'whole-frame')
reject('error not complete',lambda:p._projection(idx(b'x'+line),line,request,0),'whole-frame')
eq('terminal only',issubclass(b.DiagnosticStop,ValueError) and b.DiagnosticStop is p.DiagnosticStop,True)
eq('self end',sha(Path(__file__).read_bytes())==sys.argv[1],True)
print('NEW-JOIN PASS',n,'NO PRIVATE ACCESS OR ACTIVATION')