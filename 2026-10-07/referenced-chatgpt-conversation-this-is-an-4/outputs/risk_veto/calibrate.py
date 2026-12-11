from common import *
from scipy.special import expit
def threshold(values,kind,count):
    a=np.asarray(values,float);n=len(a);count=min(n,max(0,int(count)))
    if count==n:return dict(mode='all',threshold=None,count=n)
    if count==0:return dict(mode='none',threshold=None,count=0)
    ordered=np.sort(a) if kind=='risk' else np.sort(a)[::-1];v=float(ordered[count-1])
    mask=a<=v if kind=='risk' else a>=v
    if mask.sum()>count:
        v=float(np.nextafter(v,-np.inf if kind=='risk' else np.inf));mask=a<=v if kind=='risk' else a>=v
    return dict(mode='threshold',threshold=v,count=int(mask.sum()))
def accepted(value,rule,kind):
    if rule['mode']=='all':return True
    if rule['mode']=='none':return False
    return value<=rule['threshold'] if kind=='risk' else value>=rule['threshold']
def metrics(rows,rule,kind):
    u=[];kept=[];by={}
    for r in rows:
        yes=r['action_index'] is not None and accepted(r[kind+'_value'],rule,kind)
        v=r['B_U'] if yes else 0.;u.append(v);kept.append(yes);by.setdefault(r['scene_id'],[]).append(v)
    scene=np.array([np.mean(v) for v in by.values()]);base=sum(r['action_index'] is not None for r in rows);pos=sum(r['B_U']>1e-5 for r in rows)
    return dict(mean_U=float(np.mean(u)),cat_count=sum(v<-.5 for v in u),worst5=float(np.sort(scene)[:max(1,int(np.ceil(.05*len(scene))))].mean()),executed=sum(kept),B_executed=base,retention=sum(kept)/base if base else None,beneficial_retention=sum(v>1e-5 for v in u)/pos if pos else None)
def main():
    choice=read(RESULT/'checkpoint_choices.json');allrows=[];op=[];grid=[]
    for model in PLAN['models']:
        for f in range(5):
            rows=[]
            for k in range(4):
                steps={kind:next(r['step'] for r in choice['choices'] if (r['model'],r['fold'],r['calibration_group'],r['kind'])==(model,f,k,kind)) for kind in ['B','risk']}
                for seed in PLAN['seeds']:
                    roots={kind:RESULT/'calibration'/kind/model/str(f)/str(k)/str(seed) for kind in ['B','risk']}
                    for kind in roots:
                        meta=verify(roots[kind]/'complete.json');assert not set(meta['train_ids'])&set(groups(f)[k])
                        assert set(meta['checkpoint_selection_excluded_ids'])==set(groups(f)[k])
                    for sid in groups(f)[k]:
                        b=npz(roots['B']/str(steps['B'])/'val'/(sid+'.npz'))['scores'];risk=npz(roots['risk']/str(steps['risk'])/'val'/(sid+'.npz'))['scores']
                        ix,selected=subset(b,PANEL['native_N'][model][sid],OLD['K'][model]);d=gain(model,sid)
                        rows.append(dict(model=model,fold=f,calibration_group=k,seed=seed,scene_id=sid,action_index=ix,subset=selected,B_U=0. if ix is None else float(d[ix]),score_value=None if ix is None else float(b[ix]),risk_value=None if ix is None else float(expit(risk[ix])),B_step=steps['B'],risk_step=steps['risk']))
            assert len(rows)==240
            active=[r for r in rows if r['action_index'] is not None];values=[r['risk_value'] for r in active];scores=[r['score_value'] for r in active]
            base=metrics(rows,dict(mode='all'),'risk');candidates=[]
            for q in PLAN['retention_grid']:
                rr=threshold(values,'risk',int(np.floor(q*len(values))));sr=threshold(scores,'score',rr['count'])
                rm=metrics(rows,rr,'risk');sm=metrics(rows,sr,'score')
                record=dict(model=model,fold=f,target_retention=q,risk_rule=rr,score_rule=sr,risk_inner=rm,score_inner=sm)
                grid.append(record);candidates.append(record)
            eligible=[r for r in candidates if r['risk_inner']['mean_U']>=base['mean_U']-PLAN['max_inner_U_loss_m'] and (r['risk_inner']['beneficial_retention'] is None or r['risk_inner']['beneficial_retention']>=PLAN['min_beneficial_retention'])]
            assert eligible
            best=min(eligible,key=lambda r:(r['risk_inner']['cat_count'],-r['risk_inner']['worst5'],-r['risk_inner']['mean_U'],-r['target_retention']))
            if best['risk_inner']['cat_count']>=base['cat_count']:best=next(r for r in candidates if r['target_retention']==1.)
            op.append(dict(**best,B_inner=base,selected_without_outer_labels=True));allrows.extend(rows)
    write(RESULT/'calibration_top1.json',allrows);write(RESULT/'thresholds.json',dict(primary=op,grid=grid,outer_test_labels_used=False,contract=contract()))
    print('THRESHOLDS_LOCKED',[(r['model'],r['fold'],r['target_retention']) for r in op],flush=True)
if __name__=='__main__':main()
