from pathlib import Path
from hashlib import sha256
import sys

me=Path(__file__).resolve()
base=me.parent

def eq(tag,actual,expected):
    print(tag,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:raise SystemExit(1)
eq('self before',sha256(me.read_bytes()).hexdigest(),sys.argv[1])
for name,original in (('check_projection_h','fb297a9a75547f571eed2c6d69ea146b4b3028acd17eedaa30b3bed21e84f6e7'),
                      ('receipt_h','613b8c402d8d8ee1136cf4a6e45e22c870d17c4002eeb4944fc0592c08c89505')):
    src=(base/(name+'.py')).read_bytes()
    eq(name+' source',sha256(src).hexdigest(),original)
    eq(name+' literal',src.count(b'PLAN_MTR_ROUTE_28H.md'),1)
    new=src.replace(b'PLAN_MTR_ROUTE_28H.md',b'PLAN_MTR_ROUTE_28H_r2.md')
    out=base/(name+'_r2.py')
    with out.open('xb') as f:f.write(new)
    eq(out.name,sha256(out.read_bytes()).hexdigest(),sha256(new).hexdigest())
eq('self after',sha256(me.read_bytes()).hexdigest(),sys.argv[1])
