"""PC-only handoff, one new synthetic bucket-zero entry. Does not consume a real attempt."""
import os,sys,json
from pathlib import Path
for k in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from retained107 import mini as m
from retained107.engine import SPEC
if __name__=='__main__':
    series=m.Series(m.M,m.B,m.ordered,m.dbs,eps=1e-6)
    g=(4,'P0',0,0)
    f=m.Fixture(g)
    r=m.one(m.M,m.B,f,f.cfg,m.ordered,m.dbs,series.plants,g,{},series.evidence,1e-6)
    assert r['views']==6 and tuple(r['retained'])==m.S.SEEDS
    for s,t in r['retained'].items():
        assert s==t['seed'] and t['n']==25 and set(t['first'])|{'K1','K2','K7'}==set(SPEC['controls'])
        assert t['first']['H_cv']['outer_folds']==5
        json.dumps(t,allow_nan=False,sort_keys=True)
    print('PC delta: cal.4.P0 25 x 3, six views, joint, 7 retained controls per seed. No issuance.')
