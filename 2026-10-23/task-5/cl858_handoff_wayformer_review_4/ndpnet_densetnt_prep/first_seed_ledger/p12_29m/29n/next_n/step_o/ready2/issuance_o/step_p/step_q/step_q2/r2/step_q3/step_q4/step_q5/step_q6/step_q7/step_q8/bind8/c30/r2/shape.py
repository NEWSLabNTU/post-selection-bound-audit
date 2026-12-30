from pathlib import Path
from hashlib import sha256
import types
D=Path(__file__).resolve().parent
p=D.parent/'custody_r2.py'
b=p.read_bytes()
assert sha256(b).hexdigest()=='8e57d1b31350dfb9442310b60660d8dfab7fc8fa72e4a86d6c73f4d4ce9c1aa1'
m=types.ModuleType('shape')
m.__file__=str(p)
exec(compile(b,str(p),'exec'),vars(m))
_,j,inv=m.boot()
J=j.module(inv,'J')
caps=dict(a=1,b=2,c=3,d=4,e=5)
actual=J.charge(4096,tuple(caps.values()),1,(0,0))
print('charge observed',actual,'expected',(221184,9))
assert actual==(221184,9)
caps['e']='5'
try:J.charge(4096,tuple(caps.values()),1,(0,0))
except ValueError as e:
    print('single noninteger observed',str(e),'expected bounds')
    assert str(e)=='bounds'
else:raise AssertionError
print('RESULT: PASS')
