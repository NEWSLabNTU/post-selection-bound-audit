"""Postfit uncertainty and descriptive curves; cannot modify fitting or thresholds."""
from core import *
import csv, math

def main():
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')))
    for r in rows:
        for key in ['U','B_U','J0']:r[key]=float(r[key])
        for key in ['executed','B_executed']:r[key]=r[key]=='True'
        for key in ['fold','seed']:r[key]=int(r[key])
        for key in ['risk_logit','score_value']:r[key]=float(r[key]) if r[key] else None
    ids=sorted({r['scene_id'] for r in rows});assert len(ids)==100
    ix=np.random.default_rng(20261010).integers(0,len(ids),(PLAN['bootstrap_draws'],len(ids)))
    uncertainty=[];comparisons=[];arrays={};desc=[];areas=[]
    for model in PLAN['models']:
        for arm in ['B']+PLAN['arms']+[a+'_score_control' for a in PLAN['arms']]:
            rr=[r for r in rows if (r['model'],r['arm'])==(model,arm)]
            funcs=[lambda r:r['U'],lambda r:r['U']<-.5,lambda r:r['executed'],lambda r:r['B_executed'],lambda r:r['U']>1e-5,lambda r:r['B_U']>1e-5]
            a=np.array([[np.mean([fn(r) for r in rr if r['scene_id']==sid]) for fn in funcs] for sid in ids]);boot=a[ix].mean(1);arrays[(model,arm)]=(a,boot)
            def ratio(n,d):
                v=np.divide(boot[:,n],boot[:,d],out=np.full(len(boot),np.nan),where=boot[:,d]>0)
                return np.nanquantile(v,[.025,.975]).tolist() if np.isfinite(v).any() else None
            uncertainty.append(dict(model=model,arm=arm,cat_all_CI95=np.quantile(boot[:,1],[.025,.975]).tolist(),cat_executed_CI95=ratio(1,2),B_retention_CI95=ratio(2,3),beneficial_retention_CI95=ratio(4,5),overall_swap_rate_CI95=np.quantile(boot[:,2],[.025,.975]).tolist()))
        for first,second in [('R1','R0'),('R1','R-sham'),('R-sham','R0')]+[(a,a+'_score_control') for a in PLAN['arms']]:
            a,x=arrays[(model,first)];b,y=arrays[(model,second)]
            comparisons.append(dict(model=model,first=first,second=second,cat_all_delta=float(a[:,1].mean()-b[:,1].mean()),cat_all_delta_CI95=np.quantile(x[:,1]-y[:,1],[.025,.975]).tolist(),overall_rate_delta=float(a[:,2].mean()-b[:,2].mean()),overall_rate_delta_CI95=np.quantile(x[:,2]-y[:,2],[.025,.975]).tolist()))
        # OOF values are used exclusively for descriptive tradeoffs, never to choose deployment rules.
        for arm in PLAN['arms']+['score']:
            raw=[r for r in rows if (r['model'],r['arm'])==(model,'R0' if arm=='score' else arm)]
            active=[r for r in raw if r['B_executed']];key='score_value' if arm=='score' else 'risk_logit'
            values=sorted({r[key] for r in active},reverse=arm=='score');previous=area=0.
            for value in values:
                accepted=lambda r:r['B_executed'] and (r[key]>=value if arm=='score' else r[key]<=value)
                yes=[accepted(r) for r in raw];u=np.array([r['B_U'] if keep else 0. for r,keep in zip(raw,yes)])
                n=sum(yes);cats=int((u<-.5).sum());retention=n/len(active);risk=cats/n
                area+=risk*(retention-previous);previous=retention
                by=np.array([np.mean([v for r,v in zip(raw,u) if r['scene_id']==sid]) for sid in ids]);tail=np.sort(by)[:math.ceil(.05*len(by))]
                bp=sum(r['B_U']>1e-5 for r in raw)
                desc.append(dict(model=model,arm=arm,B_swap_retention=retention,overall_swap_rate=n/len(raw),cat_executed=risk,cat_all=cats/len(raw),mean_U=float(by.mean()),worst5=float(tail.mean()),beneficial_retention=int((u>1e-5).sum())/bp if bp else None,descriptive_only=True,ranking_signal=key))
            areas.append(dict(model=model,arm=arm,catastrophic_AURC=area,ranking_signal=key,descriptive_only=True,convention='whole-tie groups; right-end step integral; no-execution risk undefined'))
    for name,data in [('descriptive_curves.csv',desc),('uncertainty.csv',uncertainty)]:
        path=RESULT/'tables'/name
        with path.open('w',encoding='utf-8',newline='') as h:
            writer=csv.DictWriter(h,list(data[0]));writer.writeheader();writer.writerows(data)
    write(RESULT/'tables/supplement.json',dict(uncertainty=uncertainty,paired_risk=comparisons,descriptive_AURC=areas,rule_changes=False,bootstrap_unit='scene; retain all 3 seeds; conditional on fitted models',risk_curve_signal='raw logits; diagnostic only, deployed threshold uses original sigmoid protocol'))
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:
        h.write('\n风险不确定性与描述性曲线：\n\n')
        for r in comparisons:h.write(f"- {r['model']} {r['first']}−{r['second']}: catastrophic/all Δ={r['cat_all_delta']*100:+.3f}pp，scene CI[{r['cat_all_delta_CI95'][0]*100:+.3f},{r['cat_all_delta_CI95'][1]*100:+.3f}]。\n")
        h.write('\n主曲线阈值全由inner锁定，outer不重匹配。描述性OOF曲线用原始risk logit排序避免sigmoid数值饱和；它不等于部署曲线，不可选阈值。AURC只作同一B候选分布上的catastrophic诊断，不是驾驶安全风险或保证。bootstrap保留scene内全部seeds，条件于已拟合模型；极少独立危险scene时CI和AUC都不稳定。\n')
    print('SUPPLEMENT_COMPLETE',flush=True)

if __name__=='__main__':main()
