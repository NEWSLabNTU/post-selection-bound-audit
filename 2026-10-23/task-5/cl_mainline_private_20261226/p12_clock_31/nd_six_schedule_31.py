"""Local scheduling argument for Q13r, no host, dataset, or change to the running job."""
import ast, hashlib, itertools, sys
from pathlib import Path
import numpy as np

case=Path('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13r')
src=Path('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6/ND/t5')
files={'paired_pool.py':src/'cl1329_keyan11/primary_29a/p12_29h/paired_pool.py',
       'paired_h.py':src/'cl1329_keyan11/primary_29a/p12_29h/paired_h.py',
       'pool_parts.py':src/'cl1329_keyan11/primary_29a/p12_29h/pool_parts.py',
       'blocks_29g.py':Path('cl1329_keyan11/primary_29a/block_29g/blocks_29g.py')}
files.update({k:case/'rev'/k for k in ('engine.py','job29r2.py','parts_30p.py','link_n.py')})
def check(s,x,y):
    print(s,'observed',x,'expected',y)
    if x!=y: raise AssertionError(s)
def run():
    print('python',sys.version.split()[0],'numpy',np.__version__)
    manifest=(case/'SOFTWARE.tsv').read_bytes()
    check('Q13r manifest',hashlib.sha256(manifest).hexdigest(),'0dd129a9a2b1ad03c6ad037f96170452523d72e8d54b5d00d391eae0dc3846ff')
    rows=[x.split('\t') for x in manifest.decode('utf8').splitlines()]
    for name,path in files.items():
        pin=[r[-1] for r in rows if len(r)==4 and r[2].endswith('/'+name)]
        check(name,[hashlib.sha256(path.read_bytes()).hexdigest()],pin)
    tree=ast.parse(files['paired_pool.py'].read_bytes())
    node=next(i for i in tree.body if isinstance(i,ast.FunctionDef) and i.name=='schedule')
    ng=next(i for i in tree.body if isinstance(i,ast.Assign) and getattr(i.targets[0],'id',None)=='N')
    space={'np':np}
    exec(compile(ast.Module(body=[ng,node],type_ignores=[]),'paired_pool.py','exec'),space)
    n=5858
    active=3247
    samples=space['schedule'](n)
    check('schedule size',samples.shape,(2000,n))
    # Full counts only. All six must be different on ANY subset of 3247,
    # and none may be the point key (all ones) on that subset.
    counts=[np.ones(n,dtype=np.int64)]+[np.bincount(r,minlength=n) for r in samples[:6]]
    agreements=[int(np.count_nonzero(x==y)) for x,y in itertools.combinations(counts,2)]
    print('agreements among point and first six',agreements,'max',max(agreements),'minimum distinct coordinates on any live axis',active-max(agreements))
    check('all 21 agreement counts below live axis',sum(a<active for a in agreements),21)
    # Positive masses for each of the six, even if the whole excluded set were zero counts.
    z=[int(np.sum(v==0)) for v in counts[1:]]
    print('zero coordinates',z,'minimum positive coordinates retained',active-max(z))
    check('positive mass all six draws on any eligible axis',max(z)<active,True)
    print('Conclusion conditional on world completion, not evidence of site completion.')
if __name__=='__main__':
    import contextlib,traceback
    with (Path(__file__).parent/'records'/'nd_six_schedule_31.txt').open('x',encoding='utf-8') as out,contextlib.redirect_stdout(out):
        try:run()
        except Exception:
            traceback.print_exc(file=out)
            raise

