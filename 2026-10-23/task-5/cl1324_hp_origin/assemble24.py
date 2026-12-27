"""PC only. Reproducible exact source overlay, no import of run code."""
from pathlib import Path
from hashlib import sha256
import ast, difflib, zipfile, io
D=Path(__file__).resolve().parent
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise ValueError(k)
def src(k,raw,h):
    eq(k,sha256(raw).hexdigest(),h)
    return raw.decode('utf-8-sig').replace('\r\n','\n')
def edit(s,x,y):
    eq(x,s.count(x),1)
    return s.replace(x,y)
def write(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,len(b),sha256(b).hexdigest())
bundle=(D/'bound24.zip').read_bytes()
eq('bound',sha256(bundle).hexdigest(),'16e7ce29b2e043b7a5e0811ce467877e9b609f3382e5eb7c1cf3d65589f373d0')
with zipfile.ZipFile(io.BytesIO(bundle)) as z:
    caller=src('C27',z.read('server_call.py'),'b3db8c799479d9800b7cdab9df2b122247ff5ec359673ddcb549fa88de1125de')
    observer=src('observer',z.read('cl1312_hp_origin/observer.py'),'aff40de5d6aa89a32b31f2db53a33d420305337a5d2bf62d333c961f0c15c4dc')
original=observer[observer.index('def origin('):]
base=src('new operator',(D/'operator24.src').read_bytes(),'1ff60e4d0882375d6203dc1e252dd3ac9895ce5785214356f1d7513a469d0639')
call=edit(caller,'pin_bytes, review_bytes):','pin_bytes, review_bytes, witness):')
call=edit(call,'    _, _, _, after_p =',"""    modules['observer'] = NS(origin=partial(witnessed, modules['observer'], witness))
    snapshot, _, _, after_p =""")
call=edit(call,'holder.activated(initial)','holder.activated(initial, snapshot)')
obs=edit(original,'def origin(activation','def witnessed(observer,witness,activation')
obs=edit(obs,'    need(o.MANIFEST==initial.manifest==MANIFEST)',"""    captured=[]
    need(o.MANIFEST==initial.manifest==observer.MANIFEST)""")
obs=edit(obs,'        obs=observation(o,verified,a,*collect(o))',"""        outside,inside=observer.collect(o)
        obs=observer.observation(o,verified,a,outside,inside)""")
obs=edit(obs,'        return obs',"""        need(obs.authenticated and not captured)
        captured.append((initial.pc_prelog,a,inside['H.events'],o.sha(inside['pending.pc']),
                         obs.cpu[0],bound[3][1]))
        return obs""")
obs=edit(obs,'    return activation.origin_once(o,adapter,initial,verified,archive,linked,observe)',"""    result=activation.origin_once(o,adapter,initial,verified,archive,linked,observe)
    evidence,=captured
    need(result[0].pending_sha==evidence[3]==result[1].proof)
    need(witness(*evidence) is True)
    return result""")
out=base+'\n\n'+call+'\n\n'+obs
tree=ast.parse(out,feature_version=(3,10))
compile(tree,'host24.py','exec')
def args(name):
    f,=(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name==name)
    return [x.arg for x in f.args.args]
eq('entry',args('execute'),'registry record assessment bundle witness'.split())
eq('callback',args('witnessed'),'observer witness activation o adapter initial verified archive exchange'.split())
eq('handoff',len(args('handoff')),11)
eq('collect',obs.count('observer.collect(o)'),1)
eq('issue',call.count('registry.commit_prefix('),1)
eq('PA',call.count('registry.commit_continuation('),1)
eq('witness after project',obs.index('result=activation.origin_once')<obs.index('witness(*evidence)'),True)
eq('no import time calls',sum(isinstance(x,ast.Expr) and isinstance(x.value,ast.Call) for x in tree.body),0)
patch=''
for n,old,new in [('operator24.src','',base),('server_call.py',caller,call),('observer.origin',original,obs)]:
    patch+=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/'+n,'b/'+n))
write('host24.py',out.encode())
write('delta24.patch',patch.encode())
