from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,ast
dispatch=(root/r'cl_mainline_coord_resume_20261226\takeover\MTR_MAIN_HELD_LINK_CHECK_20261227.md').read_bytes()
ck('dispatch',sha(dispatch),'7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f')
fixed={}
for l in dispatch.decode('utf-8-sig').splitlines()[42:72]:
    k,kind,name,pin=l.split(' | ')
    if k in ('C920','C952','C959','C963','C973','C974','C975','C976','C1006'):
        fixed[k]=root/name[3:],pin
fixed['candidate']=(home/'receive_after_timeout.py','e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89')
fixed['diff']=(rec/'handoff02.diff','81507f57404d4a2b43d980f508afec5235c9415adf33eff09458c231c938c99d')
actual=root/'cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02'
def verify(tag):
    ck(tag+' pin count',len(fixed),11)
    for k,(f,d) in fixed.items():
        ck(tag+' '+k,sha(f.read_bytes()),d)
    ck(tag+' real path remains unused',os.path.lexists(actual),False)
verify('before')
a=fixed['C959'][0].read_bytes()
b=fixed['candidate'][0].read_bytes()
ck('changed lines',[i+1 for i,(x,y) in enumerate(zip(a.splitlines(),b.splitlines())) if x!=y],[149,156,208])
ck('only target token changed',b.replace(b"TARGET/'handoff02'",b"TARGET/'once'")==a,True)
ck('new token count',b.count(b"TARGET/'handoff02'"),3)
ck('argument unchanged',b.count(b"'--approved-once'"),1)
tree=ast.parse(b)
fns={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
ck('same two guard bodies',ast.dump(fns['prepared'].body[0]),ast.dump(fns['bridge'].body[0]))
ck('live passes prepared path',b"n = bridge(schema,wrapper,PUBLIC,prepared(TARGET/'handoff02'))" in b,True)
scratch=rec/'synthetic_handoff02'
scratch.mkdir()
fake=scratch/'mtr_womd_main_held_1227'
fake.mkdir()
old=fake/'once'
old.mkdir()
memo=old/'prior'
with memo.open('xb') as t:t.write(b'preserved')
touched=[]
def inspect(*paths):
    if not all(x==scratch or x==fake or x==fake/'handoff02' for x in paths):
        raise AssertionError('outside mock')
    touched.append(tuple(x.name for x in paths))
class Reject(Exception):pass
def need(ok,key):
    if not ok:raise Reject(key)
ns=dict(TARGET=fake,PRIVATE=scratch,inspect=inspect,need=need)
exec(compile(ast.Module(body=[fns['prepared']],type_ignores=[]),'<prepared>','exec'),ns)
prepare=ns['prepared']
ck('new prepared location',prepare(fake/'handoff02'),fake/'handoff02')
ck('mock inspections',touched,[(scratch.name,fake.name),(scratch.name,fake.name,'handoff02')])
def negative(key,p):
    try:prepare(p)
    except Reject as exc:observed=str(exc)
    except FileExistsError:observed='occupied'
    else:observed='unexpected success'
    ck('planned rejection '+p.name,observed,key)
negative('target',old)
negative('occupied',fake/'handoff02')
ck('old marker unchanged',memo.read_bytes(),b'preserved')
ck('no new file in mock old',sorted(x.name for x in old.iterdir()),['prior'])
ck('no writes by mock receiver',list((fake/'handoff02').iterdir()),[])
verify('after')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
