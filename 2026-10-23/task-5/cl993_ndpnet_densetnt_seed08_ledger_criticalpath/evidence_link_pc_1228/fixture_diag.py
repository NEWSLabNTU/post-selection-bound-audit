from pathlib import Path
import ast,hashlib,json,stat
from types import SimpleNamespace as NS
src=(Path(__file__).resolve().parent/'test_ack28.py').read_bytes()
print('fixture sha',hashlib.sha256(src).hexdigest())
t=ast.parse(src)
def used(x):
    return ((isinstance(x,ast.FunctionDef) and x.name in ['need','wire','h','original']) or
            (isinstance(x,ast.Assign) and getattr(x.targets[0],'id',None) in ['seeds','plan']) or
            (isinstance(x,ast.ClassDef) and x.name=='Fake'))
exec(compile(ast.Module([x for x in t.body if used(x)],type_ignores=[]),'<standalone fixture only>','exec'))
uid=17
for raw in src.decode().splitlines():
    if 'st_ctime_ns' in raw or 'z[case]' in raw or "if case=='seed'" in raw:print(raw)
for n in (4,5,6):
    x=Fake('changed')
    print(n,'initial',x.desc(n).st_ctime_ns)
    x.reads.append(n)
    print(n,'after',x.desc(n).st_ctime_ns)
for k in ('seed','body-seed'):
    y=json.loads(Fake(k).b[5])
    print(k,y['seed'],y['body']['seed'])
