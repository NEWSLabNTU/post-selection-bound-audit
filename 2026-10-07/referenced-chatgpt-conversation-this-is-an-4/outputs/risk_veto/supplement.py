"""Prespecified uncertainty and full-domain audit; never changes fitted models/rules."""
from common import *
import csv
sys.path.insert(0,str(ROOT))
from report import ci,scene_values,diagnostic
def inputs():
    manifest=read(INPUT/'SHA256_MANIFEST.json')
    for n,h in manifest.items():assert sha(INPUT/n)==h
    proof=read(INPUT/'feature_provenance.json');assert proof['passed']
    for r in proof['proof']:
        ids=set(r['donor_train_ids']);s=PANEL['splits'][str(r['fold'])]
        assert r['scene_id'] not in ids and not ids&set(s['outer_test'])
        if r['inner'] is not None:assert not ids&set(s['inner'][r['inner']]['predict_ids'])
    write(RESULT/'supplement_input_audit.json',dict(passed=True,original_input_files=len(manifest),original_feature_domains=len(proof['proof']),analysis_prespec_sha256=sha(ROOT/'analysis_prespec.json')))
    print('SUPPLEMENT_INPUT_AUDIT_PASS',flush=True)
def final():
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')))
    for r in rows:
        for k in ['U','B_U','J0']:r[k]=float(r[k])
        for k in ['executed','B_executed']:r[k]=r[k]=='True'
        for k in ['fold','seed']:r[k]=int(r[k])
    summary=read(RESULT/'tables/summary.json');out=[];paired=[];counts=[];decdiag=[]
    rng=np.random.default_rng(20261010);sceneids=sorted({r['scene_id'] for r in rows});ix=rng.integers(0,100,(PLAN['bootstrap_draws'],100))
    arrays={}
    for m in PLAN['models']:
        for arm in ['B','score_veto','risk_veto']:
            rr=[r for r in rows if r['model']==m and r['arm']==arm]
            a=np.array([[np.mean([func(r) for r in rr if r['scene_id']==sid]) for func in [lambda r:r['U'],lambda r:r['U']<-.5,lambda r:r['executed'],lambda r:r['B_executed'],lambda r:r['U']>1e-5,lambda r:r['B_U']>1e-5]] for sid in sceneids])
            boot=a[ix].mean(1);arrays[(m,arm)]=(a,boot)
            def ratio(n,d):
                v=np.divide(boot[:,n],boot[:,d],out=np.full(len(boot),np.nan),where=boot[:,d]>0)
                return np.nanquantile(v,[.025,.975]).tolist() if np.isfinite(v).any() else None
            out.append(dict(model=m,arm=arm,cat_all_CI95=np.quantile(boot[:,1],[.025,.975]).tolist(),cat_executed_CI95=ratio(1,2),B_retention_CI95=ratio(2,3),beneficial_retention_CI95=ratio(4,5),overall_swap_rate_CI95=np.quantile(boot[:,2],[.025,.975]).tolist()))
        for first,second in [('risk_veto','score_veto'),('risk_veto','B')]:
            a,x=arrays[(m,first)];b,y=arrays[(m,second)]
            paired.append(dict(model=m,first=first,second=second,cat_all_delta=float(a[:,1].mean()-b[:,1].mean()),cat_all_delta_CI95=np.quantile(x[:,1]-y[:,1],[.025,.975]).tolist(),coverage_delta=float(a[:,2].mean()-b[:,2].mean()),coverage_delta_CI95=np.quantile(x[:,2]-y[:,2],[.025,.975]).tolist(),near_matched_overall_rate=abs(a[:,2].mean()-b[:,2].mean())<=read(ROOT/'analysis_prespec.json')['maximum_outer_overall_swap_rate_gap_for_near_matched_claim']))
        for f in range(5):
            gs=PANEL['splits'][str(f)]
            for part,ids in [('outertrain',gs['outer_train']),('outertest',gs['outer_test'])]:
                positive=[sid for sid in ids if (gain(m,sid)<-.5).any()]
                counts.append(dict(model=m,fold=f,domain=part,scenes=len(ids),catastrophic_scenes=len(positive),catastrophic_actions=sum(int((gain(m,sid)<-.5).sum()) for sid in ids),positive_scene_ids=positive))
            for k in range(4):
                ids=[s for j,g in enumerate(groups(f)) if j!=k for s in g];positive=[sid for sid in ids if (gain(m,sid)<-.5).any()]
                counts.append(dict(model=m,fold=f,calibration_excluded_group=k,domain='calibration_train60',scenes=len(ids),catastrophic_scenes=len(positive),catastrophic_actions=sum(int((gain(m,sid)<-.5).sum()) for sid in ids),positive_scene_ids=positive))
    # How well does the operating veto detect catastrophes specifically among B Top1?
    calibration=read(RESULT/'calibration_top1.json')
    for m in PLAN['models']:
        for part in ['calibration','OOF']:
            for kind in ['risk','score']:
                if part=='calibration':
                    rr=[r for r in calibration if r['model']==m and r['action_index'] is not None];pos=miss=0;beneficial=keptpos=0
                    from calibrate import accepted
                    for r in rr:
                        rule=next(v for v in summary['operating_points'] if v['model']==m and v['fold']==r['fold'])[kind+'_rule'];kept=accepted(r[kind+'_value'],rule,kind)
                        pos+=r['B_U']<-.5;miss+=r['B_U']<-.5 and kept;beneficial+=r['B_U']>1e-5;keptpos+=r['B_U']>1e-5 and kept
                else:
                    rr=[r for r in rows if r['model']==m and r['arm']==kind+'_veto'];pos=sum(r['B_U']<-.5 for r in rr);miss=sum(r['U']<-.5 for r in rr);beneficial=sum(r['B_U']>1e-5 for r in rr);keptpos=sum(r['U']>1e-5 for r in rr)
                decdiag.append(dict(model=m,part=part,kind=kind,catastrophic_B_Top1=pos,missed_catastrophic=miss,catastrophic_veto_recall=(pos-miss)/pos if pos else None,beneficial_retention=keptpos/beneficial if beneficial else None))
    write(RESULT/'tables/supplement.json',dict(uncertainty=out,paired_risk=paired,independent_risk_scene_counts=counts,Top1_veto_recall=decdiag,rule_changes=False,analysis_prespec_sha256=sha(ROOT/'analysis_prespec.json')))
    text='\n## 风险不确定性与独立scene审计\n\n'
    for r in paired:text+=f"- {r['model']} {r['first']}−{r['second']}: catastrophic/all Δ={r['cat_all_delta']*100:+.3f}个百分点, CI[{r['cat_all_delta_CI95'][0]*100:+.3f},{r['cat_all_delta_CI95'][1]*100:+.3f}], 实际执行率是否相近(≤5个百分点)={r['near_matched_overall_rate']}。\n"
    for r in decdiag:text+=f"- {r['model']} {r['part']} {r['kind']}: catastrophic Top1={r['catastrophic_B_Top1']}, 漏检={r['missed_catastrophic']}, veto recall={r['catastrophic_veto_recall']}, beneficial retention={r['beneficial_retention']}。\n"
    text+='\n危险样本按独立scene统计、完整记录在tables/supplement.json；所有95%CI用scene bootstrap并保留scene内3seeds。有限样本下未出现catastrophic不等于风险为零。普通score与risk未在outer重匹配，执行率相差超过5个百分点时不声称主operating point给出matched-coverage信息增益。\n'
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:h.write(text)
    print('SUPPLEMENT_COMPLETE',flush=True)
if __name__=='__main__':
    if '--inputs' in sys.argv:inputs()
    else:final()
