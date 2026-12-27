"""PC-only delta. Reuse the authored in-memory data generator, never its old loader."""
from pathlib import Path
from io import BytesIO
import hashlib,sys,json,os,functools
from types import SimpleNamespace as NS
for key in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import assemble as build
code=here/'code'
sys.path[:0]=[str(code),str(code/'tree'/build.ENTRY)]
import main as M,adapter_r3 as B,s5_timing as A,source5 as S,numpy as np
import policies,torch
from retained107 import independent5 as O
import k6_projection_r2,k6_directed_pc
assert M.code()==json.loads((code/'code.json').read_bytes())
assert len(M.code())==63
assert M.r.cl298_core.RSS_LIMIT_GB==12
policies.core.Config=functools.partial(policies.core.Config,threads=1)
x=build.get(build.S/'retained107/mini.py','85f83f419db7151ce9ea1b12da99198da8286f41defcd8bccb1c7838a54bad0d').decode()
exec(compile(x[x.index("from retained107.engine import Series"):],'<invented>', 'exec'),globals())
assert all(code in Path(m.__file__).resolve().parents for m in (M,B,O,A,S,policies,k6_projection_r2,k6_directed_pc))
assert torch.get_num_threads()==1 and not torch.cuda.is_initialized() and not __import__('sys').modules.get('host5')
print('PC delta, 63 bound files, 25 invented windows, no prior entry, CPU only')
if sys.argv[1:]==['check_import']: sys.exit(0)
assert sys.argv[1:]==['delta']
z=Series(M,B,ordered,dbs,eps=1e-6)
for g in ((0,'P0',0,0),DIRECTED):
    f=Fixture(g)
    r=one(M,B,f,f.cfg,ordered,dbs,z.plants,g,z.base,z.evidence,1e-6)
    assert r['views']==6 and len(r['retained'])==3
    a,b=(r['table_check'][k] for k in ('primary','supplement'))
    assert a['scope']=='E9' and a['group']==g and a['passing']==r['passing']
    assert a['primary_rows']==(0,8,24,32)[len(a['passing'])]
    print(g, 'primary',a['primary_rows'],'supplement',b)
    assert b['status'] in ('complete','no_passing','incomplete') and b['columns']==33
ev=z.evidence
assert len(ev.events)==24 and ev.faults() and ev.cv_both()
assert set(ev.endpoints)=={'joint','seed only'}
assert all(e[:1]==(DIRECTED,) and e[3:5]==('control_accepted','mutation_rejected') and e[5] and e[6]>0 for e in ev.events)
print('fault pairs',len(ev.events),'directed',ev.endpoints)
print('PC DELTA PASS no full-size run, no T1')
