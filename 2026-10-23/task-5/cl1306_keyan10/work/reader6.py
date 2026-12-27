from context6 import *
import ast
dst='readers/'
src={'DX01':'cl298_core','DX02':'features','DX03':'cl240_core','DX04':'cl253_core','DX05':'cl259_core',
     'DX06':'analysis_core','DX07':'cl243_core','DX08':'cl245_core','DX17':'statistics_core','DX22':'items18_k31',
     'DX25':'cl244_core','OB32':'features_v1','OB33':'cl172_analysis','OB35':'cl155_posthoc','OB36':'cache_build',
     'RX01':'native','RX02':'independent','RX03':'k6_cells','RX04':'joint'}
for k,nm in [('RC01','cl247_core'),('RC02','cl248_core')]:
 new(k,dev/('cl298/'+nm+'.py'));src[k]=nm
new('RC03',dev/'womdr/common.py');src['RC03']='common'
table=[('module','original','sha256','selection','candidate','local_imports')]
for k,nm in src.items():
 p=identify(k)
 t=p.read_text('utf-8-sig')
 select='complete'
 if k=='OB32':
    t='\n'.join(t.splitlines()[:204])+'\n';select='through ctx_vec L204'
 if k=='OB33':
    t='import numpy as np\n'+'\n'.join(t.splitlines()[95:150])+'\n';select='L96-150 dynamic K,L only'
 if k=='OB35':
    t='import math\nimport numpy as np\n'+'\n'.join(doc(k)[34:36]+doc(k)[117:126])+'\n';select='L35-36 and 118-126'
 if k=='OB36':
    t='import numpy as np\nCUR=20\nPAST=21\n'+'\n'.join(doc(k)[130:138])+'\n';select='L131-138 anchor 20 history 21'
 if k=='DX02':t=t.replace('from cl131 import','from . import').replace('from cl162 import','from . import')
 if k=='DX03':t=t.replace('K = 14','K = 31');select='K31, no old K14 default in imports'
 if k=='DX22':
    assert 'reshape(31, L)' in t and 'reshape(14, L)' not in t
 t=re.sub(r'(?m)^import (cl[0-9]+_\w+|analysis_core) as ',r'from . import \1 as ',t)
 t=re.sub(r'(?m)^from (cl[0-9]+_\w+) import ',r'from .\1 import ',t)
 if k=='RX01':
    # Avoid using an accidental WF probability tolerance as an MTR gate.
    t=t.replace("need(model in ('WF','MTR') and list(physical)==menu(slots,outs))","need(model in ('WF','MTR') and list(physical)==menu(slots,outs))")
    t=t.replace('raise ValueError("N4 basis outside offered set: separate N4 specification required")','raise ValueError("N4 basis outside offered set: hold affected joint fit, preserve support")')
 tree=ast.parse(t);imports=[]
 for x in ast.walk(tree):
    if isinstance(x,ast.ImportFrom) and x.level:
        imports+=([x.module] if x.module else [a.name for a in x.names])
 assert set(imports)<=set(src.values()),(k,imports)
 out(dst+nm+'.py',t)
 table.append((nm,str(p.relative_to(T)),sha(p),select,sha(R/dst/(nm+'.py')),','.join(imports)))
tab('readers/LINKS.tsv',table)
print(len(table)-1)
for k in ['OB33','OB35','DX01','DX02','DX17','DX22']:
 print(src[k],next(v[-1]for v in table if v[0]==src[k]))
