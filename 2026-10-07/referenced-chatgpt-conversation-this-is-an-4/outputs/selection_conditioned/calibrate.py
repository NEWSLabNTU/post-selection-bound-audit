from core import *
threshold,accepted,metrics=oldcal.threshold,oldcal.accepted,oldcal.metrics
from scipy.special import expit
def main():
    choices=read(RESULT/'checkpoint_choices.json');op=[];grid=[];allrows=[];original=read(PREV/'results/thresholds.json')
    for arm in PLAN['arms']:
        for model in PLAN['models']:
            for f in range(5):
                rows=[]
                for k in range(4):
                    step=next(x['step'] for x in choices['choices'] if (x['arm'],x['model'],x['fold'],x['calibration_group'])==(arm,model,f,k))
                    for seed in PLAN['seeds']:
                        p=risksource(arm,'calibration',model,f,seed,k=k);meta=verifyrisk(p,arm);assert not set(meta['train_ids'])&set(groups(f)[k])
                        for sid in groups(f)[k]:
                            b,b_step,bmeta=bscores('calibration',model,f,seed,sid,k);rs=npz(p/str(step)/'val'/(sid+'.npz'))['scores'];ix,selected=subset(b,PANEL['native_N'][model][sid],OLD['K'][model]);d=gain(model,sid)
                            rows.append(dict(arm=arm,model=model,fold=f,calibration_group=k,seed=seed,scene_id=sid,action_index=ix,subset=selected,B_U=0. if ix is None else float(d[ix]),score_value=None if ix is None else float(b[ix]),risk_value=None if ix is None else float(expit(rs[ix])),risk_logit=None if ix is None else float(rs[ix]),B_step=b_step,risk_step=step))
                assert len(rows)==240
                active=[r for r in rows if r['action_index'] is not None];base=metrics(rows,dict(mode='all'),'risk');candidates=[]
                for q in PLAN['retention_grid']:
                    rr=threshold([r['risk_value'] for r in active],'risk',int(np.floor(q*len(active))));sr=threshold([r['score_value'] for r in active],'score',rr['count'])
                    r=dict(arm=arm,model=model,fold=f,target_retention=q,risk_rule=rr,score_rule=sr,risk_inner=metrics(rows,rr,'risk'),score_inner=metrics(rows,sr,'score'));candidates.append(r);grid.append(r)
                eligible=[r for r in candidates if r['risk_inner']['mean_U']>=base['mean_U']-PLAN['max_inner_U_loss_m'] and (r['risk_inner']['beneficial_retention'] is None or r['risk_inner']['beneficial_retention']>=PLAN['min_beneficial_retention'])];assert eligible
                best=min(eligible,key=lambda r:(r['risk_inner']['cat_count'],-r['risk_inner']['worst5'],-r['risk_inner']['mean_U'],-r['target_retention']))
                if best['risk_inner']['cat_count']>=base['cat_count']:best=next(r for r in candidates if r['target_retention']==1.)
                if arm=='R0':
                    prev=next(r for r in original['primary'] if r['model']==model and r['fold']==f)
                    for key in ['target_retention','risk_rule','score_rule','risk_inner','score_inner']:assert best[key]==prev[key],key
                op.append(dict(**best,B_inner=base));allrows.extend(rows)
    write(RESULT/'calibration_top1.json',allrows);write(RESULT/'thresholds.json',dict(primary=op,grid=grid,outer_test_labels_used=False,contract=contract()));print('THRESHOLDS_LOCKED',[(r['arm'],r['model'],r['fold'],r['target_retention']) for r in op],flush=True)
if __name__=='__main__':main()
