"""Local generated data only. Reference uses the unchanged single-stream Series."""
from pathlib import Path
import hashlib, json, os, sys, time, dataclasses
from collections import Counter
for key in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
p=Path(__file__).resolve().parent
src=p.parents[1]/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5'
sys.path[:0]=[str(src),str(p)]

def require(x):
    if not x: raise ValueError("PC fixture mismatch")

def canonical(v):
    if dataclasses.is_dataclass(v):
        return ['record',type(v).__name__,canonical(dataclasses.asdict(v))]
    if isinstance(v,dict):
        return ['mapping',sorted([[canonical(k),canonical(z)] for k,z in v.items()],key=lambda kv:repr(kv[0]))]
    if isinstance(v,(tuple,list,set)):
        return [type(v).__name__,[canonical(x) for x in (sorted(v) if isinstance(v,set) else v)]]
    if hasattr(v,'tolist'): return canonical(v.tolist())
    return v

def digest(data):
    b=json.dumps(canonical(data),allow_nan=False,separators=(',',':')).encode()
    return hashlib.sha256(b).hexdigest()

def load_mini():
    from retained107 import mini as m
    import torch
    require(torch.get_num_threads()==1 and not torch.cuda.is_initialized())
    require(len(m.ordered)==25 and [x['id'] for x in m.ordered]==['fixture'+str(i) for i in range(25)])
    require(all(db.checkpoint=='synthetic' for db,_ in m.dbs.values()))
    return m

def source():
    folder=src/'retained107'
    return digest({a.name:a.read_bytes().hex() for a in folder.glob('*.py') if a.name!='check_delta.py'})

def signature(rows,summary):
    require(len(rows)==107 and len(summary['eligibility'])==107)
    require(not summary['zero_proven'] and not summary['release'] and summary['scope']=='E9')
    require(summary['proof']==dict(oracle_agrees=True,cv_both=True,faults_covered=True))
    require(all(len(r['retained'])==3 and r['views']==6 for r in rows.values()))
    return dict(code=source(),groups=len(rows),order=digest(tuple(rows)),
                controls=digest([r['retained'] for r in rows.values()]),
                rows=digest(rows),diagnostics=digest(summary['diagnostics']),
                eligibility=digest(summary['eligibility']),summary=digest(summary),
                proof=summary['proof'],training=summary['training'],release=summary['release'])

if __name__=='__main__':
    start=time.monotonic()
    code=source()
    m=load_mini()
    s=m.Series(m.M,m.B,m.ordered,m.dbs,eps=1e-6)
    print('PC serial 25 invented windows CPU only',code,flush=True)
    for i,g in enumerate(s.plan,1):
        f=m.Fixture(g)
        actual,row=s.next(f,f.cfg)
        require(actual==g)
        if i in (1,2,12,36,76,100,107):
            print(i,round(time.monotonic()-start,2),flush=True)
    require(code==source())
    print(json.dumps(signature(s.results,s.summary()),sort_keys=True),flush=True)
