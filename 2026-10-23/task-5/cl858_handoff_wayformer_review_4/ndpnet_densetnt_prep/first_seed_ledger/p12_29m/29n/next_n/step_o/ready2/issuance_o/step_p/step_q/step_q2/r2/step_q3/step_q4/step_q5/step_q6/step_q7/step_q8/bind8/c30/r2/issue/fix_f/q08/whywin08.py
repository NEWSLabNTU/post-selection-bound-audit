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

base=q.get(D/'final08.py','8858dac30a321e924b149ce884b800ed0e68ebb5dc09688c31978e6ed74d181b').decode()
exec(base[base.index('files=['):base.index("print('Windows clean")])
print('Windows diagnostic only, identical environment and input',r.returncode)
print(r.stderr.decode('utf8','replace')[:900])
