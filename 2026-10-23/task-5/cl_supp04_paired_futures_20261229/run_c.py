"""Pre-bound entry point. No production endpoint or load utility."""
from pathlib import Path
import sys, time, json
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import paired_b3 as M, pending04 as test, fixtures
def audit_sources():
    M.bind(['run_c.py','planC.md','c_entry.md','pending04.py','reference04.py','examples04.py','base.py','fixtures.py',
            'paired_b3.py','Kernel.cs','worker.ps1','timeplan_b3.md'])
    for f,h in [
    ('pending04.py','6fa1e73e625a71bb271d07fe90078b86f67d288ebd5a4758d993ea23161e7bbe'),
    ('reference04.py','b1b2b000eec9102fddc2cf60cf1a1347847f3ab7b3f564d99aecea4836c6ad6d'),
    ('examples04.py','689f64a5ca2d885d31a844de640ea070d6437e884e48cb4d0869d57642c18f60'),
    ('base.py','c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa'),
    ('fixtures.py','67f831191d5a04c4b8f47fd7d41eb616fab10cdafbfcb4e63760beaf8ac8b53e'),
    ('paired_b3.py','da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c'),
    ('Kernel.cs','fa5dc7ae375a2b9e4c89bfcf7e94021f7e456439ea7885395d795616c976bdfd'),
    ('worker.ps1','677305f4a593485ba353e88258346e6d53c8234b2c1b783c2b1a8fc66e627529'),
    ('planC.md','6d24ef3b654e56d2a8685568b1aa57449c2bf73cee349851cc392f3a193e28ac')]:
        got=M.filehash(here/f)
        test.log('binding',f,got,h,got==h)

def full_draws():
    # Use only the B3 synthetic timing output. Recalculate both decompositions independently for each draw.
    dest=M.REC/'b3'
    manifest=json.loads((dest/'timed.json').read_text('utf8'))
    with np.load(dest/'timed.npz',allow_pickle=False) as a:
        inputs={k.removeprefix('windows_'):a[k] for k in a.files if k.startswith('windows_')}
        draws={k.removeprefix('draws_'):a[k] for k in a.files if k.startswith('draws_')}
    for key in ('timed.json','timed.npz'):
        M.say('synthetic input',key,M.filehash(dest/key))
    dim=(3,5858)
    test.log(46,'window shapes',sorted(set(v.shape for v in inputs.values())),[dim],all(v.shape==dim for v in inputs.values()))
    test.log(49,'point plus replicates',sorted(set(v.shape for v in draws.values())),[(2001,)],all(v.shape==(2001,) for v in draws.values()))
    test.accounting(inputs,'B3 windows')
    test.accounting(draws,'B3 draws')
    rows=np.random.Generator(np.random.PCG64(20261115)).integers(0,5858,(2000,5858))
    test.log(46,'shared draw order',M.digest(rows),manifest['shared_draws'],M.digest(rows)==manifest['shared_draws'])
    for k,mat in inputs.items():
        x=mat.astype(float).mean(axis=0)
        expected=np.r_[x.mean(),np.concatenate([x[g].mean(1) for g in np.array_split(rows,50)])]
        test.close(49 if k in ('scoring','shape','change','gate','question1','question2','shape_limit','second_limit') else 46,
                   'full draw column '+k,draws[k],expected,1e-8)
        ci=[expected[0],*np.quantile(expected[1:],[.025,.975])]
        test.close(46,'full band '+k,manifest['summary'][k],ci,1e-8)
    for k in ('Q','R','D'):
        counts=inputs[k+'_act'].sum(axis=1).tolist()
        M.say(k,'act counts',counts)
    M.say('draw count',len(rows),'synthetic columns',len(inputs),'one batch per seed and outer',len(manifest['choices']))

def main():
    start=time.perf_counter()
    audit_sources()
    M.say('C BEGIN')
    # Preserve the original comparisons. Also print the small numerical observations, including the hand examples.
    compare=test.close
    def report(prop,item,a,b,eps,want=True):
        if prop in (41,44,50):
            print(prop,item,'observed value',a,'reference',b,'want equal',want)
        return compare(prop,item,a,b,eps,want)
    test.close=report
    # Group by shared fixture to avoid re-running an intervention.
    with M.Engine() as eng:
        for name,fn,args in [('39 40',test.exclusions,(M,eng,fixtures.make)),('41 42 47',test.geometric,(M,eng)),
                        ('43',test.tiny,(M,eng)),('44 50',test.hands,(M,eng)),('45 46 47 48 49',test.worlds,(M,eng,fixtures.make))]:
            M.say('BEGIN',name)
            t=time.perf_counter()
            fn(*args)
            M.say('END',name,'seconds',time.perf_counter()-t,'certificates so far',eng.count,'peak bound mm',eng.gap)
    full_draws()
    M.say('PLAN C CHECKS COMPLETE','seconds',time.perf_counter()-start,'max gap mm',eng.gap,'python peak',M.peak(),'worker peak',eng.high)
if __name__=='__main__':main()
