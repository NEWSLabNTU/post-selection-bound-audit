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
from textwrap import dedent
import re
text=read(D/'CALL4.txt','55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e').decode()
sources={'Q':read(D/'owner4.py','40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7'),'Y':side}
for name,i in [('U',7310),('B',7595),('M',7406),('K',1575)]:
    sources[name]=ref(z,i).read_bytes()
def sig(o,n):
    fn,=[f for f in ast.parse(sources[o]).body if isinstance(f,ast.FunctionDef) and f.name==n]
    return len(fn.args.args),{a.arg for a in fn.args.kwonlyargs}
calls=[]
for block in re.findall(r'(?m)(?:^    .*\n)+',text):
    if block.lstrip().startswith('python '):continue
    for c in ast.walk(ast.parse(dedent(block))):
        if isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute):
            name=c.func.value.id
            fn=c.func.attr
            calls.append(fn)
            eq(name+'.'+fn,(len(c.args),{k.arg for k in c.keywords}),sig(name,fn))
eq('calls',len(calls),12)
old=(D/'check4_bill.py').read_bytes()
new=(D/'check4_e.py').read_bytes()
eq('fixture-only',new.replace(b'    digest=staticmethod(K.digest)\n',b'')==old,True)
print('RESULT: PASS')
