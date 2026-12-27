from context9 import *
from types import SimpleNamespace
import sys,ast
sys.path.insert(0,str(R/'hp'))
import pc_link_r2 as pc
b=identify('YH00').read_bytes()
lines=pc.obligations(b)
assert len(lines)==18 and sum(r[-1]for r in lines[:15])==24104
for changed in (b+b'\n',b.replace(b'NOT_SPENT',b'USED',1),b.replace(b'4819',b'4818',1)):
    try:pc.obligations(changed)
    except ValueError:continue
    raise ValueError('invalid plan accepted')
for t in (None,SimpleNamespace(authenticated=False)):
    lock=pc.reconcile(None,b,t,t,None,None,None,None)
    assert lock=={'run':'HP07-a01','retry':False,'state':'LOCK','technical_independence':False}
module=ast.parse(identify("ZA89").read_text('utf8'))
keys={n.attr for n in ast.walk(module)if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id=='pre'}
assert keys.issubset(set(pc.Pre._fields))
print('PASS: exact plan 15 H / 24104, 3 gated weights. Three mutations rejected, absent/unverified channels lock. Attributes match. No live receipt, positive scenario or issuance.')

extra=ast.parse(identify("YH11").read_text("utf8"))
pnames={n.attr for n in ast.walk(extra)if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id=="pre"}
assert pnames.issubset(set(pc.Pre._fields))
import inspect
source=inspect.getsource(pc.reconcile)
assert source.index("x.authenticated is True")<source.index("result=disposition(")
assert "heldout.reopened is False" in source
print("Static fields and strict authentication checks before disposition confirmed.")
