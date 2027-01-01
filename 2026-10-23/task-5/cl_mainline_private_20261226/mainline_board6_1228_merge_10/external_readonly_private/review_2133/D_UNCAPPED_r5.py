"""D, same predeclared negative control; inject fault only into an ephemeral module."""
from pathlib import Path
import hashlib,sys,types,inspect
from fractions import Fraction as Q
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import candidate as ct, plane_29d as pl
assert hashlib.sha256(Path(ct.__file__).read_bytes()).hexdigest()=='cd473b15ae9175d1b3d78762a2caf4b2ff2e4cbf046f5a5c039c9fe5448ee32b'
y=np.tile([3.,4.],(1,30,1))
r=(y,(('x',False,-y),),(Q(0),))
# True minimum 5. Same feasible direction projection, objective, order check.
old=('inverse',Q(5),Q(0),Q(0))
ok=ct._alternative_witness(r,old,[])
assert ok[2]<=Q(5)
s=inspect.getsource(ct._alternative_witness)
s=s.replace('z = residual(beta)[2]','z = residual(beta)[0]')
s=s[:s.index('    for i in range(0,len(numer),2):')]+s[s.index('    raw = tuple(Q(p,d)'):]
s='\n'.join(l for l in s.splitlines() if 'training-unit-repair' not in l and 'training-alternate-unit' not in l)
env=vars(ct).copy();exec(compile(s,'D_drop_unit_only','exec'),env)
try:env['_alternative_witness'](r,old,[])
except Exception as err:
 assert str(err)=='training-alternate-order', (type(err).__name__,str(err))
 print('D original lower',float(ok[2]),'true optimum 5; uncapped 25 rejected by',str(err))
else:raise AssertionError('must fail without unit bound')
