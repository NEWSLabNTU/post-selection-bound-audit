"""Unissued E9-only cost comparison, with no input reader or host entry."""
import numpy as np

def retained(policies,scenes,actions,targets,speeds,design,history,*,seed,geometry_result,scope,model):
    check=policies.check
    check((scope,model)==('E9','NDPNet') and geometry_result is not None,'NDP synthetic view required')
    check(len(scenes)==len(actions)==len(targets)==len(speeds)==len(history)
          and np.shape(design)==(len(scenes),29),'policy inputs')
    d,lab,uniform,b=policies.tables(scenes,history,seed)
    d.v0=np.asarray(speeds)
    k1=policies.second(scenes,geometry_result)
    k2,k7=policies.paired(scenes,b)
    core=policies.core
    cfg=core.Config()
    si=core.SYSTEMS.index(seed)
    first={'S0':dict(policies.report(np.zeros(d.n)),acted=0,rate=0.0),
           'R_swap':dict(policies.report(uniform),acted=int(d.repl.sum()),rate=policies.avg(d.repl))}
    def add(name,acts):
        cells=core.components(d,lab,si,acts)
        check(not (acts.g & ~d.repl).any(),'ineligible action')
        first[name]=dict(policies.report(cells['U']),acted=int(acts.g.sum()),rate=policies.avg(acts.g),
            selected_mean_mm=policies.avg(cells['U'][acts.g]),
            components_mm={k:policies.avg(v) for k,v in cells.items() if k!='U'})
    add('H_cv_zero',core.apply_threshold(d,'swap',d.hcv_s,d.hcv_row,0.,d.repl_eval))
    fits=[]
    h=core.nested(d,lab,si,'H_cv',cfg,fits)
    add('H_cv',h['oof'])
    first['H_cv'].update(fits=len(fits),outer_folds=len(h['selections']),exploratory=False)
    core.setup_torch(cfg)
    return dict(scope='PC synthetic sensitivity comparison only',seed=int(seed),n=d.n,
                n_eligible=int(d.repl.sum()),first=first,K1=k1,K2=k2,K7=k7)
