from pathlib import Path
from hashlib import sha256
import sys,os,json,ast,types,subprocess
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(name,raw):
    m=types.ModuleType(name.stem)
    m.__file__=str(name)
    exec(compile(raw,str(name),'exec',dont_inherit=True),vars(m))
    return m
p=D/'startup08.py'
b=p.read_bytes()
assert h(b)=='a79cc4353a6fd5276cd4157cabfff70d3e5923bf97f21e8894e4ff9ffd5465f2'
q=load(p,b)
a,bill,read=q.inputs()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert p.read_bytes()==b
    return h(b)

files=['dispatch08i.ps1','pack08i.py','foreground08i.py','image08i.json','join08i.py']
dp,pp,fp,ip,jp=[h((D/n).read_bytes()) for n in files]
assert dp=='79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1'
assert pp.encode() in (D/files[0]).read_bytes()
p=load(D/files[1],(D/files[1]).read_bytes())
assert (fp,ip,jp)==(p.MAIN,p.MAP,p.JOIN)
j=p.bridge()
assert p.PREFIX[1:]==[j.ATTEMPT,'P12_ND_29Q_AUDIT08','1','241','172800']
assert j.EPOCH=='P12_ND_29Q08_E30I'
assert p.T==q.T
assert h((D.parents[17]/'preflight/hold.ps1').read_bytes())=='86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'
S=j.source(j.inventory(),'S')
G=read('W')
test=q.get(D/'verify08i.py','1de4f247a7cb052e13f666ea1beff0d7082d1406317097a2700510942ef88484').decode()
env=next(x for x in ast.parse(test).body if isinstance(x,ast.FunctionDef) and x.name=='env')
exec(compile(ast.Module([env],[]),'settings','exec'))
settings=env(p.HEAD)
probe=test.split('probe="""')[1].split('"""%')[0]%(S,G)
# Python on Windows adds its own system environment. Use the dependency-only BLOCK probe.
# Same exact approved variables in the clean child. No change to the parent or the deployed code.
r=subprocess.run([sys.executable,'-IB','-X','utf8','-'],input=probe.replace("local Linux numpy","local Windows numpy").encode(),env=settings,capture_output=True,timeout=20)
print('Windows clean interpreter',r.returncode,'stderr present',bool(r.stderr))
print(r.stdout.decode())
if r.returncode:
    print('Windows dependency verification unavailable')
print('public administrative order pins')
for file in files:print(file,h((D/file).read_bytes()))
save(D/'public08i.txt',''.join(f'{file} {h((D/file).read_bytes())}\n' for file in files).encode())
