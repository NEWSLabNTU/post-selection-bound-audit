"""Read the already-consumed administrative request in its original custody.
No command execution, no new operational request or output of the payload."""
from pathlib import Path
import json,sys,types,ast,traceback,hashlib
X=Path(__file__).resolve().parent
D=X/'review'
O=X.parent
def need(b):
    if not b:raise ValueError
def h(b):return hashlib.sha256(b).hexdigest()
def read(f,pin):
    need(f.resolve(strict=True)==f and f.stat().st_nlink==1)
    b=f.read_bytes()
    need(h(b)==pin)
    return b
def reject(f,*a):
    try:f(*a)
    except ValueError:return
    raise AssertionError
def module(f,b):
    s=types.ModuleType(f.stem)
    s.__file__=str(f)
    exec(compile(b,s.__file__,'exec',dont_inherit=True),vars(s))
    return s
def test():
    top=Path(json.load(sys.stdin))
    need(not list((top/'ssh_log').iterdir()))
    mark=json.loads((top/'P12_ND_29Q08.consumed').read_bytes())
    need(mark[2:5]==['P12_ND_29Q08','P12_ND_29Q_AUDIT08',1] and mark[6]=='e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f')
    saved=read(top/'request.sh',mark[8])
    need(saved==read(top/'command.guard',mark[8]))
    manifest=dict(s.split() for s in read(D/'manifest.txt','c5b8c6470815677dbc81d74a70e7a88156b778ef8b4e165a9adcbdc31148ef8b').decode().splitlines())
    need(len(manifest)==5)
    checked={n:read(D/n,p) for n,p in manifest.items()}
    old=module(O/'pack08i.py',read(O/'pack08i.py','0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295'))
    new=module(D/'pack09.py',checked['pack09.py'])
    need(old.T==new.T and new.WRAP==old.WRAP and new.HOST==old.HOST)
    guard=module(top/'ssh_log.py',read(top/'ssh_log.py',old.WRAP))
    need(new.HOST in guard.HOSTS)
    def classify(b):
        text=b.decode('utf8','replace')
        return (len(list(guard.DENY.finditer(text))),any(not all(any(t.startswith(p) for p in guard.ALLOWED_RM) for t in r.split()[1:] if not t.startswith('-')) for r in guard.RM.findall(text)))
    need(classify(saved)==(1,False))
    reject(new.validate_transport,saved)
    src,prior,p0=old.original()
    fg,sw,pins=new.original()
    need(set(prior)==set(sw) and {k for k in prior if prior[k]!=sw[k]}=={'phase','side'})
    need(all(prior[k].replace(b'P12_ND_29Q08',b'P12_ND_29Q09')==sw[k] for k in ('phase','side')))
    j=new.bridge()
    inv=j.inventory()
    side,support=j.proposed09(inv)
    need(side=={k[5:]:h(v) for k,v in sw.items() if k.startswith('side/')} and len(side)==3)
    need(support=={k[8:]:h(v) for k,v in sw.items() if k.startswith('support/')} and len(support)==9)
    need(j.ATTEMPT=='P12_ND_29Q09' and j.EPOCH.endswith('_EUNASSIGNED'))
    reject(j.bind09,D,'',12873)
    W='worker_q3.py'
    key='side/'+W
    Y=j.module(inv,'side')
    prev=j.prior_inventory()
    oldY=j.module(prev,'side')
    oldS=j.module(prev,'S')
    S=j.module(inv,'S')
    oldfiles={name:j.source(prev,k) for name,k in [(W,'W'),('service_q3.py','S'),('deploy_q2.py','Z')]}
    oldY.exact(oldfiles)
    need(oldfiles[W]==sw[key]==prior[key]==j.source(inv,'W') and oldS.GUARD==S.GUARD==pins[key])
    need(oldY.PINS[W]==Y.PINS[W]==pins[key]==j.module(inv,'issue').PINS['worker'])
    subset=ast.Module([n for n in ast.parse(fg).body if isinstance(n,ast.FunctionDef) and n.name in ('h','need','side09')],[])
    space={'sha256':hashlib.sha256}
    exec(compile(subset,'foreground09','exec'),space)
    attach=space['side09']
    transport={k:v for k,v in sw.items() if k!=key}
    bound=attach(transport,pins,oldfiles,oldS,Y)
    Y.exact(bound)
    need(bound=={k[5:]:v for k,v in sw.items() if k.startswith('side/')} and bound[W] is oldfiles[W])
    reject(attach,sw,pins,oldfiles,oldS,Y)
    reject(attach,transport,pins,{k:v for k,v in oldfiles.items() if k!=W},oldS,Y)
    reject(attach,transport,pins,{**oldfiles,W:oldfiles[W]+b' '},oldS,Y)
    reject(attach,transport,{**pins,key:'0'*64},oldfiles,oldS,Y)
    print('original and new guard pins, full side/support inventory, duplicate, absent, altered bytes and wrong pin: PASS')
    # Parse only the JSON literal on the exact binder line. No use of eval on code.
    start=old.HEAD.encode()+src+b'\ntry:\n    values=unbox(data('
    need(saved.startswith(start))
    arg,sep,_=saved[len(start):].partition(b'))\n    result=run(values,')
    need(sep)
    values=old.parse(ast.literal_eval(arg.decode('ascii')))
    need(old.compose(values)==saved)
    candidate=new.compose(values)
    need(classify(candidate)==(0,False))
    need(candidate.count(arg)==1 and candidate.count(ascii(transport).encode())==1 and candidate.count(ascii(pins).encode())==1)
    need(not list((top/'ssh_log').iterdir()))
    print('original request exact reconstitution: PASS, original denied, same fields in review transport: no refusal')
    print('only static comparison, no generation acceptance, no station, empty audit retained')
if __name__=='__main__':
    try:test()
    except BaseException as e:
        print('STOP',type(e).__name__,[(v.name,v.lineno) for v in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
