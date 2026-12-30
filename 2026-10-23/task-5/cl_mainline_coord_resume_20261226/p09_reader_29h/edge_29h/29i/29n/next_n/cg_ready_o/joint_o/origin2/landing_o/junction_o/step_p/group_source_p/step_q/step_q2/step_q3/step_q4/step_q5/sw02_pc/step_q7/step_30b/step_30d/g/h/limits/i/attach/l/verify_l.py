"""30L only. No host worker, endpoints, business events or external inputs."""
import ast
from hashlib import sha256
from pathlib import Path
import re
from threading import Lock
from types import ModuleType

p = Path(__file__).resolve().parent
lines = (p / 'records/inputs').read_text(encoding='utf8').splitlines()
def check(name, actual, expected):
    print(name, 'observed', actual, 'expected', expected, flush=True)
    if actual != expected:
        raise ValueError(name)

src = {}
for row in lines[:27]:
    n, pin, path = row.split(' ', 2)
    raw = Path(path).read_bytes()
    check(n, sha256(raw).hexdigest(), pin)
    src[int(n)] = raw
for n in (1,7,9):
    data = src[n+1].decode('utf-8-sig').splitlines()
    check(n, (data[1],data[-1]), ('draft sha256 after fill: '+sha256(src[n]).hexdigest(), 'RESULT: PASS'))

def module(n):
    m = ModuleType('local_review')
    exec(compile(src[n], 'ordinary.py', 'exec', dont_inherit=True), vars(m))
    return m
f, k, codec, base, a = map(module, (26,12,13,15,16))
check('pinned pair', f.PAIR, sha256(src[12]).hexdigest())
check('input signature', f.review_flow.__code__.co_varnames[:18],
      ('pair',)+k.review_pair.__code__.co_varnames[:17])
check('field selections', f.FIELDS, next(ast.literal_eval(x.value) for x in ast.parse(src[20]).body
      if isinstance(x,ast.Assign) and x.targets[0].id=='FIELDS'))
schedule = list(f._order())
check('size',len(schedule),28+6*2915)
check('names',sorted(set(n for n,m in schedule)),sorted(set(k.PRODUCERS)-{'packet'}))
check('ends', [schedule[0],schedule[-1]], [('attest_loaded',None),('confirm','RETURN')])
check('closing', [n for n,m in schedule[-7:]], 'closed same_store confirm end journal confirm confirm'.split())
check('per-window ordering', all([n for n,m in schedule[i:i+5]]==['confirm','begin','same_pair','complete','key']
      and all(m==j+1 for n,m in schedule[i+1:i+5]) for j,i in enumerate(range(21+2915,len(schedule)-7,5))), True)
for n, mark in [('same_shard',None), ('confirm','FETCH'), ('key',None)]:
    check((n,mark),sum(op==n and (mark is None or mark==x) for op,x in schedule),2915)

def rejected(fn):
    try:
        fn()
    except (ValueError, base.Disabled) as exc:
        return type(exc).__name__, str(exc)
    return 'unexpected', ''

# Opaque fixture header, not a claim of authentication or granted action.
def header(seed):
    raw = codec.wire([seed,91,92,0,'packet',[]])
    return f._request(codec,raw,91,92,0,'packet',0)
check('ordinary header',header(20261006),[])
check('wrong seed',rejected(lambda:header(20261007))[0],'ValueError')
def shape(name, count):
    raw = codec.wire([20261006,91,92,1,name,[None]*count])
    return f._request(codec,raw,91,92,1,name,k.PRODUCERS[name][1])
for name, (_,arity) in k.PRODUCERS.items():
    check(name, (len(shape(name,arity)), rejected(lambda:shape(name,arity+1))[0]), (arity,'ValueError'))

# Directly check the new guard and single-use failure path, with no real packet or event.
flow = object.__new__(f._Flow)
flow.lock, flow.a, flow.observer, flow.scope = Lock(), a, base._Observer(), None
check('missing independent spawn',rejected(flow._spawn),('Disabled','observer.read'))
flow.serial = 1
check('missing confinement before parse',rejected(lambda:flow.exchange(1,b'')),('Disabled','observer.read'))
check('terminal',flow.serial,None)
check('retry',rejected(lambda:flow.exchange(1,b''))[0],'ValueError')
for line in lines:
    if line.startswith('>'):
        check(line,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',line,re.I),[])
for label,data in [('flow',src[26]),('review',Path(__file__).read_bytes())]:
    names = sorted(set(ast.unparse(x.func) for x in ast.walk(ast.parse(data)) if isinstance(x,ast.Call)))
    print(label,names)
    check(label,[op for op in names if op.split('.')[-1] in {'socket','connect','bind','listen','dispatch','launch','render','reserve','kill','unlink','remove','rmtree','rename','chmod','chown'}],[])
