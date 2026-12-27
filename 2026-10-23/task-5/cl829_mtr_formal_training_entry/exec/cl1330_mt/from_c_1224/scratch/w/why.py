import json, runpy, sys
from pathlib import Path
code=Path(sys.argv[1]); path,pin=json.loads(Path(sys.argv[2]).read_bytes())
sys.path.insert(0,str(code))
import numpy as np
from fit29 import analysis_core as A
right=A.correction_tables
def f(dev,error,keys,eligible,strict):
    try: return right(dev,error,keys,eligible,strict)
    except ValueError as e:
        print(e,'n',dev.n,'finite error',np.isfinite(error).all(),'v0 finite',np.isfinite(dev.v0).all())
        for k in keys:
            m=eligible[k]; print(sorted(k), int(m.sum()), [int((m&(dev.v0>=a)&(dev.v0<b)).sum()) for a,b in ((0,9),(9,16),(16,99))])
        print('v0',np.sort(dev.v0)[-6:]); raise
A.correction_tables=f
sys.argv=['prelabel41.py',path,pin,'20261006']
runpy.run_path(str(code/'prelabel41.py'),run_name='__main__')
