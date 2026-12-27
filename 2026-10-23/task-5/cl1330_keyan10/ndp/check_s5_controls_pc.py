"""PC-only controls delta. Generated 25-window fixture, no server or real data."""
from pathlib import Path
import functools,hashlib,importlib.util,json,sys,time
import numpy as np
P=Path(__file__).resolve().parent
src=P.parents[1]/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5'
sys.path[:0]=[str(P),str(src)]
from s5_controls_pc import retained

def check(b):
    if not b: raise ValueError('PC synthetic contrast')
def pin(p,h):
    check(hashlib.sha256(p.read_bytes()).hexdigest()==h)
def canon(v):
    return json.dumps(v,sort_keys=True,allow_nan=False,separators=(',',':'))
def main():
    pin(src/'full107/FILES.sha256','d93067cb0e47521294d6c5d26c5702063a643b013daa384617a93e0d42b9f30f')
    for line in (src/'full107/FILES.sha256').read_text().splitlines():
        h,f=line.split('  ')
        pin(src/'full107'/f,h)
    from full107 import mini as m
    pol=m.policies
    pin(Path(pol.__file__),'23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455')
    pin(Path(pol.core.__file__),'9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a')
    # The original mini fixture replaces run by a stub. Restore the real policy runner
    # in a separate module and reduce only its auxiliary learning workload.
    spec=importlib.util.spec_from_file_location('fixture_baseline',pol.__file__)
    baseline=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(baseline)
    check(baseline.core.N_FOLDS==5 and baseline.core.BUDGETS==(1000,3000,10000))
    baseline.core.Config=functools.partial(baseline.core.Config,threads=1,
                                    budgets=(1,2,3),batch=32,rank_windows=4,rank_pairs=8)
    check(len(m.ordered)==25)
    for j,w in enumerate(m.ordered):
        check(w['id']=='fixture'+str(j))
        hist=w['history']
        hist.update(cand_ids=w['outside'],slot_ids=w['slots'],
                    cand_obj_trajs=np.zeros((1,21,39)),cand_obj_trajs_mask=np.ones((1,21),bool))
        hist['s0_obj_trajs'][1:, :, 0]=np.arange(1,32)[:,None]
        hist['cand_obj_trajs'][0,:,0]=j/2
    stats=[]
    def delta(scenes,actions,targets,speeds,design,fit,history,*,seed,geometry_result):
        check(len(scenes)==25 and all(not a for a in actions))
        args=(scenes,actions,targets,speeds,design)
        opts=dict(seed=seed,geometry_result=geometry_result)
        def unexpected(*a,**k):raise ValueError('duplicate geometry fit')
        t=time.monotonic()
        old=baseline.run(*args,unexpected,history,**opts)
        middle=time.monotonic()
        new=retained(pol,*args,history,scope='E9',model='NDPNet',**opts)
        new_time=time.monotonic()-middle
        keys=('seed','n','n_eligible','K1','K2','K7')
        check(all(canon(old[k])==canon(new[k]) for k in keys))
        check(set(new['first'])=={'H_cv_zero','H_cv','S0','R_swap'})
        check(canon({k:old['first'][k] for k in new['first']})==canon(new['first']))
        check(all(old['first'][k]['fits']==25 for k in ('G_direct','P_del','G_rank')))
        check(new['first']['H_cv']['outer_folds']==5)
        stats.append((seed,round(middle-t,3),round(new_time,3)))
        return new
    pol.run=delta
    baseline.core.setup_torch(baseline.core.Config())
    series=m.Series(m.M,m.B,m.ordered,m.dbs,eps=1e-6)
    if sys.argv[1:]==['accept-fixture']:
        groups=[g for g in series.plan if g[0]==0]
        check(len(groups)==7)
        base={}
        for group in groups:
            f=m.Fixture(group)
            v=m.one(m.M,m.B,f,f.cfg,m.ordered,m.dbs,series.plants,group,base,series.evidence,1e-6)
            check(v['views']==6 and [r[0] for r in stats[-3:]]==list(m.S.SEEDS))
            print('synthetic only',group,'25 x 3, two views per seed, joint checked',flush=True)
        check(len(stats)==21)
    else:
        check(not sys.argv[1:])
        group=(1,'P0',0,0)
        f=m.Fixture(group)
        g,v=series.next(f,f.cfg)
        check(g==group and v['views']==6 and [r[0] for r in stats]==list(m.S.SEEDS))
        print('PC synthetic only, 25 invented windows x 3 seeds, P0, 6 views and joint checked.')
    print('Exact shared reports: S0 R_swap H_cv_zero H_cv K1 K2 K7.')
    print('Three extra learner types x 25 fits/seed. Toy steps 1,2,3 only. No production estimate.')
    if not sys.argv[1:]:
        print('Per seed toy wall seconds (scaled auxiliary fits, retained controls):',stats)
if __name__=='__main__':main()
