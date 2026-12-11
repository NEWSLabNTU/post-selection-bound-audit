"""Postfit mechanism checks only; no checkpoint, weights or threshold choices."""
from core import *
from scipy.special import expit
import csv,itertools
helpers=legacy_module('report');diag=helpers.diagnostic;scene_values=helpers.scene_values;ci=helpers.ci
learning=legacy_module('risk_learning_diagnostics')
def wmetrics(y,v,w):
    auc=learning.weighted_auc(y,v,w);pos=w[y].sum();ap=None
    if pos:
        order=np.argsort(-v,kind='stable');yy=y[order];vv=v[order];ww=w[order];ends=np.r_[np.flatnonzero(np.diff(vv)!=0),len(vv)-1];tp=np.cumsum(ww*yy);mass=np.cumsum(ww);ap=float(np.sum(np.diff(np.r_[0,tp[ends]])/pos*tp[ends]/mass[ends]))
    return dict(AUC=auc,AP=ap,cat_diagnostic_recall_logit0=float(np.sum(w[y]*(v[y]>0))/pos) if pos else None,cat_logit_quantiles=np.quantile(v[y],[0,.1,.5,.9,1]).tolist() if y.any() else None)
def main():
    ch=read(RESULT/'checkpoint_choices.json');summary=[];perfold=[];support=[];probes=[]
    for model in PLAN['models']:
        for arm in PLAN['arms']:
            for part in ['train','OOF']:
                yy=[];vv=[];ww=[];scenes=set();danger=set()
                for f in range(5):
                    ids=PANEL['splits'][str(f)]['outer_train' if part=='train' else 'outer_test']
                    for seed in PLAN['seeds']:
                        p=risksource(arm,'outer',model,f,seed);step=ch['outer_steps'][arm][model][str(f)];y=[];v=[];w=[]
                        for sid in ids:
                            d=gain(model,sid);score=npz(p/str(step)/('train' if part=='train' else 'val')/(sid+'.npz'))['scores'];assert len(d)==len(score)
                            if not len(d):continue
                            y.append(d<-.5);v.append(score);w.append(np.full(len(d),1/len(d)));scenes.add(sid)
                            if (d<-.5).any():danger.add(sid)
                        y=np.concatenate(y);v=np.concatenate(v);w=np.concatenate(w);perfold.append(dict(model=model,arm=arm,part=part,fold=f,seed=seed,**wmetrics(y,v,w)));yy.append(y);vv.append(v);ww.append(w)
                y=np.concatenate(yy);v=np.concatenate(vv);w=np.concatenate(ww);macro=[r['AUC'] for r in perfold if (r['model'],r['arm'],r['part'])==(model,arm,part) and r['AUC'] is not None]
                summary.append(dict(model=model,arm=arm,part=part,scope='scene_equal_all_action_raw_logits',action_model_observations=len(y),cat_action_model_observations=int(y.sum()),unique_scenes=len(scenes),unique_cat_scenes=len(danger),mean_defined_fold_seed_AUC=float(np.mean(macro)) if macro else None,**wmetrics(y,v,w)))
            for f in range(5):
                for pair in itertools.combinations(range(4),2):
                    name='_'.join(map(str,pair))
                    for seed in PLAN['seeds']:
                        p=risksource(arm,'deep',model,f,seed,pair=name);meta=verifyrisk(p,arm)
                        if arm!='R0':
                            ss=read(p/'training_support.json');support.append(dict(model=model,arm=arm,stage='deep',fold=f,pair=list(pair),seed=seed,cat_scenes=len({r['scene_id'] for r in ss if r['cat_actions']}),near_cat_scenes=len({r['scene_id'] for r in ss if r['near_cat_actions']}),selected_cat_scenes=len({r['scene_id'] for r in ss if r['crossfit_Top1_cat']}),cat_mass=float(np.mean([r['cat_probability_mass'] for r in ss])),rows=ss))
                        for step in [100,1000]:
                            for part,ids in [('train',meta['train_ids']),('val',meta['validation_ids'])]:
                                yy=[];vv=[];ww=[]
                                for sid in ids:
                                    d=gain(model,sid);score=npz(p/str(step)/part/(sid+'.npz'))['scores']
                                    if len(d):yy.append(d<-.5);vv.append(score);ww.append(np.full(len(d),1/len(d)))
                                probes.append(dict(model=model,arm=arm,fold=f,pair=list(pair),seed=seed,step=step,part=part,**wmetrics(np.concatenate(yy),np.concatenate(vv),np.concatenate(ww))))
    rows=read(RESULT/'calibration_top1.json');th=read(RESULT/'thresholds.json');toprecall=[]
    for model in PLAN['models']:
        for arm in PLAN['arms']:
            rr=[r for r in rows if (r['model'],r['arm'])==(model,arm) and r['action_index'] is not None];cats=[r for r in rr if r['B_U']<-.5];miss=0
            for r in cats:
                rule=next(x['risk_rule'] for x in th['primary'] if (x['arm'],x['model'],x['fold'])==(arm,model,r['fold']));miss+=oldcal.accepted(r['risk_value'],rule,'risk')
            toprecall.append(dict(model=model,arm=arm,part='calibration',cat_count=len(cats),unique_cat_scenes=len({r['scene_id'] for r in cats}),missed=miss,veto_recall=(len(cats)-miss)/len(cats) if cats else None))
    decisions=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')));extreme=[];concentrations=[];rates=[]
    for r in decisions:
        r['U']=float(r['U']);r['B_U']=float(r['B_U']);r['executed']=r['executed']=='True';r['seed']=int(r['seed']);r['fold']=int(r['fold'])
    for model in PLAN['models']:
        for arm in PLAN['arms']:
            rr=[r for r in decisions if (r['model'],r['arm'])==(model,arm)];cats=[r for r in rr if r['B_U']<-.5]
            toprecall.append(dict(model=model,arm=arm,part='OOF',cat_count=len(cats),unique_cat_scenes=len({r['scene_id'] for r in cats}),missed=sum(r['U']<-.5 for r in cats),veto_recall=sum(not r['executed'] for r in cats)/len(cats) if cats else None))
            if model=='WF':extreme.append(dict(arm=arm,extreme_mean_U=float(np.mean([r['U'] for r in rr if r['scene_id']=='aefc75dc572356d4__0'])),other99_mean_U=float(np.mean([v for s,v in scene_values(rr).items() if s!='aefc75dc572356d4__0']))))
        for a,b in [('R1','R0'),('R1','R-sham'),('R-sham','R0')]:
            x=scene_values([r for r in decisions if (r['model'],r['arm'])==(model,a)]);z=scene_values([r for r in decisions if (r['model'],r['arm'])==(model,b)]);delta={s:x[s]-z[s] for s in x};order=sorted(delta,key=lambda s:abs(delta[s]),reverse=True);total=sum(delta.values());s=order[0]
            concentrations.append(dict(model=model,first=a,second=b,largest_absolute_delta_scene=s,scene_delta=delta[s],net_gain_fraction=delta[s]/total if total else None,remaining99_delta=float(np.mean([v for t,v in delta.items() if t!=s])),scene_deltas=delta,posthoc=True))
    write(RESULT/'tables/diagnostics.json',dict(all_action_summary=summary,per_fold_seed=perfold,deep_train_support=support,deep_100_1000_probes=probes,Top1_veto_recall=toprecall,WF_extreme_sensitivity=extreme,concentration=concentrations,raw_logits=True,diagnostic_cutoffs_not_deployment_threshold=True,rule_changes=False))
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:
        h.write('\n全部action的风险拟合与泛化（scene-equal；原始logit）：\n\n')
        for r in summary:h.write(f"- {r['model']} {r['arm']} {r['part']}: pooled AUC={r['AUC']}，defined-fold/seed mean AUC={r['mean_defined_fold_seed_AUC']}，独立危险scene={r['unique_cat_scenes']}。\n")
        h.write('\n危险Top1 veto recall：\n\n')
        for r in toprecall:h.write(f"- {r['model']} {r['arm']} {r['part']}: {r['cat_count']}次/{r['unique_cat_scenes']}独立scene，漏检{r['missed']}，recall={r['veto_recall']}。\n")
        h.write('\n净收益集中度（事后诊断，不修改主结果）：\n\n')
        for r in concentrations:h.write(f"- {r['model']} {r['first']}−{r['second']}: 最大绝对变化scene={r['largest_absolute_delta_scene']}，贡献比={r['net_gain_fraction']}，其余99平均ΔU={r['remaining99_delta']*1000:+.3f}mm。\n")
    print('MECHANISM_DIAGNOSTICS_COMPLETE',flush=True)
if __name__=='__main__':main()
