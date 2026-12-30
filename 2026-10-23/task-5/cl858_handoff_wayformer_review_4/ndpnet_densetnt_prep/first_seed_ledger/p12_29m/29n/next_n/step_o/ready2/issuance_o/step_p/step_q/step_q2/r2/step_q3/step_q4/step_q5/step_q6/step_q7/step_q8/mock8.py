import json,types,sys
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
eq('plan',h((D/'PLAN8.txt').read_bytes()),'44739091e06bdf184807c053827dd7ce27ce94d4ceb77e5d1d374729cc6e719a')
r=types.ModuleType('preflight')
r.__file__=str(D/'recover8.py')
raw=Path(r.__file__).read_bytes()
eq('source',h(raw),'03d8f35226e536f4998d300c9611cb5650879a3b13b2c50916060b5330bc793a')
exec(compile(raw,r.__file__,'exec'),vars(r))
doc,side,sup,L,U,Y,ordinary=r.sources()
def mock(v,expected,label,count):
    request=b'demo\n'
    out=json.dumps(dict(state=label,files=v.parse(expected),time_ns=1,bytes=count)).encode()
    meta=json.dumps(dict(n=1,rc=0,host=v.HOST,start='x',end='y',request_sha256=h(request),
        stdout_sha256=h(out),stderr_sha256=h(b''))).encode()
    parts={'stdout.txt':out,'stderr.txt':b'','meta.json':meta,'index.jsonl':meta,'request.txt':b'demo\r\n'}
    return types.SimpleNamespace(REQUEST=h(request),REPLY=h(expected),post=v.post,parse=v.parse),dict(request=request,parts=parts,expected=expected,code=0)
u,s=mock(U,r.ref(sup,7912)[1],'SUPPORT_READ_BACK',99295)
y,b=mock(Y,r.ref(side,7715)[1],'SIDE_READ_BACK',28869)
def check(t):return L.mapping(u,y,support=s,side=t,ordinary=ordinary)
eq('synthetic shape',list(map(len,check(b))),[9,3])
for k,wrong in [('request',dict(b,request=b'z')),('stdout',dict(b,parts={**b['parts'],'stdout.txt':b'x'})),('missing',dict(b,parts={}))]:
    try:check(wrong)
    except (ValueError,KeyError):print(k,'rejected')
    else:raise AssertionError(k)
print('RESULT: PASS')
