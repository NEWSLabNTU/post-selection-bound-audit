"""Synthetic only. Keep original code and rows, re-run selected expensive cell, plus common 600k."""
from pathlib import Path
import hashlib
src=Path(r'cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.py').resolve()
own=src.read_bytes()
sha=hashlib.sha256(own).hexdigest()
print('r9 code',sha,'target','38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c')
assert sha=='38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c'
lines=own.decode("utf-8").splitlines()
g={'__file__':str(src),'__name__':'__main__'}
exec('\n'.join(lines[8:76]),g)
import numpy as np
# Three fixed witnesses, single shared stream, one pooled quantile, not 8 means.
loss=g['loss']
d=np.column_stack([loss(z) for z in [g['sets'][g['ends'].argmin()],g['probe'],g['keep']]])
print('fixed list index',np.argmin(g['ends']),'probe = .5*311; gain',g['gain'])
fresh=np.random.default_rng(20261227)
out=np.concatenate([fresh.multinomial(3200,np.full(32,1/32),size=20000)@d/3200+g['gain'] for _ in range(30)],0)
print('same pooled 600000/list,mid,descent',np.quantile(out,[.0245,.025,.0255],axis=0),'expected positive sign for each .025')
print('30011 original function incl inheritance, 60 list/13 starts, normal formula not percentile; target low60 +.0180 family -.0066')
res=g['cellrun'](30011,.20,'signal',60)
print('30011',np.round(res,9),'match rounding',abs(res[3]-.0180)<.00005 and abs(res[4]+.0066)<.00005)
print('time seconds',g['time'].time()-g['t0'],'scope excludes 40 copy, remaining 36 no-signal/flat/signal cases + speed benchmark')