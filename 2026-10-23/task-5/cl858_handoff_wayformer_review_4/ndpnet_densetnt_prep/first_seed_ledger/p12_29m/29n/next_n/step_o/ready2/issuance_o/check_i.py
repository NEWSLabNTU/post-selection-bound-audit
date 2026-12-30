"""Only new pure joins. Never open a binding, render a credential, call a
deployer, impersonate an observer, or run a parent."""
from pathlib import Path
from types import SimpleNamespace
from hashlib import sha256
import ast
D=Path(__file__).resolve().parent
P=D.parents[1]
def eq(k,v,e):
    print(k,'observed',v,'expected',e)
    if v!=e:raise AssertionError(k)
def reject(k,fn,reason):
    try:fn()
    except ValueError as e:eq(k,str(e),reason)
    else:raise AssertionError(k)
def source(path,h):
    b=path.read_bytes()
    eq(path.name,sha256(b).hexdigest(),h)
    return b
def load(b):
    scope={'__name__':'review'}
    exec(compile(b,'pure','exec'),scope)
    return SimpleNamespace(**scope)
source(D/'PLAN_I.txt','11b35679d4e7dde406c5e152e9da748303764367b72cf939defb10ceafde02c9')
kpin='d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b'
b=source(D/'kit_o.py',kpin)
K=load(b)
J=load(source(D.parent/'join2.py','4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b'))
bill=(P/'preflight/SOFTWARE.tsv').read_bytes()
names=K.slots(bill)
eq('directories exist in bill',len(names),5)
eq('loader two source names',set(K.originals((P.parents[2]/'29n2/load_n2.py').read_bytes()))==K.PAIR,True)
# Independent test vector separate from supplied bytes.
truth={'reference_n.py':b'a','landing_pin.py':b'b','issuer_n.py':b'c','keeper_n.py':b'd','entry_n.py':b'e'}
h=lambda raw:sha256(raw).hexdigest()
source_map={n:h(truth[n]) for n in K.PAIR}
approval={names[n]:(h(v),1,1) for n,v in truth.items()}
pair={'reference_n.py':b'a','landing_pin.py':b'b'}
derived={'issuer_n.py':b'c','keeper_n.py':b'd','entry_n.py':b'e'}
issuer=h(b'c')
def check(s=source_map,t=derived,a=approval,i=issuer):
    return K.pack(J,bill,s,t,pair,a,i)
locks,obs,caps=check()
eq('exact slots',len(locks)==len(obs)==len(caps)==5,True)
reject('source changed',lambda:check(s={**source_map,'landing_pin.py':h(b'z')}),'source-lock')
reject('extra',lambda:check(a=dict(approval,extra=1)),'inventory')
reject('swapped',lambda:check(t={**derived,'keeper_n.py':b'e','entry_n.py':b'd'}),'payload')
reject('cap',lambda:check(a={**approval,names['keeper_n.py']:(h(b'd'),2,1)}),'allowance')
reject('issuer',lambda:check(i=h(b'x')),'issuer')
reject('entry',lambda:check(t={**derived,'entry_n.py':b'x'}),'payload')
def terms(raw=b'arbitrary',epoch='unit',cap=9):
    K.terms_ok(J,('/fixture/opaque',h(b'arbitrary'),'unit'),raw,epoch,cap)
    return True
eq('opaque length boundary',terms(),True)
reject('wrong bytes',lambda:terms(raw=b'changed'),'control')
reject('unbound',lambda:terms(epoch=''),'trust')
reject('size',lambda:terms(cap=8),'control-size')
tree=ast.parse(b)
calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and getattr(n.func,'attr','')=='complete_tree']
eq('single existing call site',len(calls),1)
fn=next(n for n in tree.body if getattr(n,'name','')=='install_once')
eq('precheck before installation',fn.body[1].value.func.id=='verify' and
   fn.body[-4].value.func.id=='need' and fn.body[-3].value is calls[0],True)
eq('exact return checked',fn.body[-2].value.func.id=='need' and isinstance(fn.body[-1],ast.Return),True)
eq('no extra supervisor',sum(getattr(n.func,'attr','') in ('enter','supervise','parent')
                           for n in ast.walk(tree) if isinstance(n,ast.Call)),0)
source(D/'kit_o.py',kpin)
print('RESULT: PASS')
