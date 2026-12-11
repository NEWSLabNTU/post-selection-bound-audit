from common import *
from calibrate import accepted
from scipy.special import expit
from scipy.stats import rankdata
import csv,math
def ci(values):
    a=np.asarray(values,float);rng=np.random.default_rng(20261010);ix=rng.integers(0,len(a),(PLAN['bootstrap_draws'],len(a)))
    return np.quantile(a[ix].mean(1),[.025,.975]).tolist()
def scene_values(rows,key='U'):
    by={}
    for r in rows:by.setdefault(r['scene_id'],[]).append(r[key])
    return {sid:float(np.mean(v)) for sid,v in by.items()}
def summarize(rows):
    a=np.asarray(list(scene_values(rows).values()));executed=sum(r['executed'] for r in rows);base=sum(r['B_executed'] for r in rows);cat=sum(r['U']<-.5 for r in rows)
    beneficial=sum(r['U']>1e-5 for r in rows);bp=sum(r['B_U']>1e-5 for r in rows)
    return dict(mean_U=float(a.mean()),CI95=ci(a),worst5=float(np.sort(a)[:max(1,math.ceil(.05*len(a)))].mean()),worst10=float(np.sort(a)[:max(1,math.ceil(.10*len(a)))].mean()),overall_swap_rate=executed/len(rows),B_swap_retention=executed/base if base else None,cat_executed=cat/executed if executed else None,cat_all=cat/len(rows),cat_count=cat,executed_count=executed,beneficial_retention=beneficial/bp if bp else None,beneficial_all=beneficial/len(rows),positive_seeds=sum(np.mean([r['U'] for r in rows if r['seed']==s])>0 for s in PLAN['seeds']),positive_folds=sum(np.mean([r['U'] for r in rows if r['fold']==f])>0 for f in range(5)),seeds={str(s):float(np.mean([r['U'] for r in rows if r['seed']==s])) for s in PLAN['seeds']},folds={str(f):float(np.mean([r['U'] for r in rows if r['fold']==f])) for f in range(5)},relative_improvement=float(a.mean()/np.mean([r['J0'] for r in rows])))
def diagnostic(rows,scorekey='risk_value',targetkey='cat'):
    if not rows:return dict(n=0,positive=0,AUC=None,AP=None)
    y=np.asarray([r[targetkey] for r in rows],bool);v=np.asarray([r[scorekey] for r in rows],float);pos=int(y.sum());neg=len(y)-pos
    auc=float((rankdata(v)[y].sum()-pos*(pos+1)/2)/(pos*neg)) if pos and neg else None
    ap=None
    if pos:
        order=np.argsort(-v,kind='stable');yy=y[order];vv=v[order];tp=np.cumsum(yy);ends=np.r_[np.flatnonzero(np.diff(vv)!=0),len(vv)-1]
        old=0;ap=0.
        for j in ends:ap+=(tp[j]-old)/pos*tp[j]/(j+1);old=tp[j]
        ap=float(ap)
    return dict(n=len(y),positive=pos,positive_scenes=len({r['scene_id'] for r in rows if r[targetkey]}),AUC=auc,AP=ap)
def export(name,rows):
    q=RESULT/'tables'/name;q.parent.mkdir(parents=True,exist_ok=True)
    if not rows:return
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with q.open('w',encoding='utf-8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=keys);w.writeheader();w.writerows(rows)
def derive(b,rule,kind,arm,q=None):
    yes=b['B_executed'] and (kind is None or accepted(b[kind+'_value'],rule,kind))
    return dict(**b,arm=arm,target_retention=q,executed=bool(yes),U=b['B_U'] if yes else 0.)
def main():
    thresholds=read(RESULT/'thresholds.json');assert thresholds['contract']==contract() and not thresholds['outer_test_labels_used']
    raw=list(csv.DictReader((BASE/'results/tables/per_scene.csv').open(encoding='utf-8-sig')));baseline=[r for r in raw if r['objective']=='B'];assert len(baseline)==600
    decisions=[];curverows=[];top1=[];training=[];actiondiag=[];riskcounts=[];brows=[]
    for model in PLAN['models']:
        for f in range(5):
            op=next(r for r in thresholds['primary'] if r['model']==model and r['fold']==f)
            rules=[r for r in thresholds['grid'] if r['model']==model and r['fold']==f]
            for seed in PLAN['seeds']:
                root=RESULT/'outer/risk'/model/str(f)/str(seed);meta=verify(root/'complete.json');step=max(int(p.name) for p in root.iterdir() if p.is_dir() and p.name.isdigit())
                riskstate=torch.load(root/str(step)/'model.pt',weights_only=True,map_location='cpu');constant=riskstate['constant_logit']
                bbase=BASE/'results/refit/B'/model/str(f)/'all'/str(seed);bmeta=e.verify(bbase/'complete.json');bstep=bmeta['continuous_updates']
                bstate=torch.load(bbase/str(bstep)/'ranker.pt',weights_only=True,map_location='cpu');bm=ranker();bm.load_state_dict(bstate['state_dict']);bm.eval()
                s=PANEL['splits'][str(f)]
                # Train decision-distribution diagnostics use the frozen B80 checkpoint.
                tb=SceneBatch([(sid,INPUT/'outer_features'/model/str(f)/'train'/(sid+'.npz')) for sid in s['outer_train']],model,'cpu')
                for sid,bscore in tb.arrays(bm).items():
                    ix,_=subset(bscore,PANEL['native_N'][model][sid],OLD['K'][model]);rs=npz(root/str(step)/'train'/(sid+'.npz'))['scores'];d=gain(model,sid)
                    if ix is not None:training.append(dict(model=model,fold=f,seed=seed,scene_id=sid,cat=bool(d[ix]<-.5),risk_value=float(expit(rs[ix])),B_U=float(d[ix])))
                riskscenes=set();riskactions=0
                for sid in s['outer_test']:
                    bscore=npz(bbase/str(bstep)/'scores'/(sid+'.npz'))['scores'];rs=npz(root/str(step)/'val'/(sid+'.npz'))['scores'];d=gain(model,sid);ix,ss=subset(bscore,PANEL['native_N'][model][sid],OLD['K'][model])
                    saved=next(r for r in baseline if r['model']==model and int(r['fold'])==f and int(r['seed'])==seed and r['scene_id']==sid)
                    u=0. if ix is None else float(d[ix]);assert abs(u-float(saved['U']))<1e-8
                    b=dict(model=model,fold=f,seed=seed,scene_id=sid,B_step=bstep,risk_step=step,action_index=ix,B_executed=ix is not None,B_U=u,J0=float(saved['J0']),score_value=None if ix is None else float(bscore[ix]),risk_value=None if ix is None else float(expit(rs[ix])),original_subset=ss)
                    brows.append(b);decisions.append(derive(b,None,None,'B'))
                    for kind in ['score','risk']:
                        decisions.append(derive(b,op[kind+'_rule'],kind,kind+'_veto'))
                        for r in rules:curverows.append(derive(b,r[kind+'_rule'],kind,kind+'_veto',r['target_retention']))
                    if ix is not None:top1.append(dict(**b,cat=u<-.5))
                    y=d<-.5;riskactions+=int(y.sum())
                    if y.any():riskscenes.add(sid)
                    aa=[dict(scene_id=sid,cat=bool(v),risk_value=float(z)) for v,z in zip(y,expit(rs))]
                    actiondiag.append(dict(model=model,fold=f,seed=seed,scene_id=sid,**diagnostic(aa),catastrophic_recall_0p5=float(np.mean(expit(rs[y])>.5)) if y.any() else None))
                riskcounts.append(dict(model=model,fold=f,seed=seed,training_scene_equal_cat_prevalence=meta['scene_equal_prevalence'],training_positive_weight=meta['positive_weight'],constant_fallback=meta['constant_fallback'],test_cat_actions=riskactions,test_cat_scenes=len(riskscenes)))
    summaries=[];paired=[];curves=[];perfect=[];diagnostics=[];sens=[]
    calibration=read(RESULT/'calibration_top1.json')
    for model in PLAN['models']:
        for arm in ['B','score_veto','risk_veto']:
            rr=[r for r in decisions if r['model']==model and r['arm']==arm];summaries.append(dict(model=model,arm=arm,**summarize(rr)))
        base=[r for r in decisions if r['model']==model and r['arm']=='B'];bs=scene_values(base)
        for first,second in [('score_veto','B'),('risk_veto','B'),('risk_veto','score_veto')]:
            rr=[r for r in decisions if r['model']==model and r['arm']==first];ss=[r for r in decisions if r['model']==model and r['arm']==second];x=scene_values(rr);z=scene_values(ss);diff=[x[s]-z[s] for s in x]
            ex=[r['executed'] for r in rr];ez=[r['executed'] for r in ss]
            paired.append(dict(model=model,first=first,second=second,delta_mean_U=float(np.mean(diff)),CI95=ci(diff),noninferiority_2mm=ci(diff)[0]>-.002,overall_swap_rate_gap=float(np.mean(ex)-np.mean(ez))))
        for kind in ['score','risk']:
            for q in PLAN['retention_grid']:
                rr=[r for r in curverows if r['model']==model and r['arm']==kind+'_veto' and r['target_retention']==q]
                curves.append(dict(model=model,arm=kind+'_veto',target_retention=q,**summarize(rr)))
        pp=[dict(r,U=0. if r['U']<-.5 else r['U'],executed=r['executed'] and r['U']>=-.5) for r in base]
        perfect.append(dict(model=model,diagnostic='perfect_catastrophic_Top1_veto',**summarize(pp),delta_U=float(np.mean([r['U'] for r in pp])-np.mean([r['U'] for r in base])),not_upper_bound=True))
        for part,rr in [('train',training),('calibration',[dict(r,cat=r['B_U']<-.5) for r in calibration if r['action_index'] is not None]),('OOF',top1)]:
            diagnostics.append(dict(model=model,part=part,**diagnostic([r for r in rr if r['model']==model])))
        if model=='WF':
            for arm in ['B','score_veto','risk_veto']:
                rr=[r for r in decisions if r['model']==model and r['arm']==arm];ext=[r['U'] for r in rr if r['scene_id']=='aefc75dc572356d4__0'];other=[r for r in rr if r['scene_id']!='aefc75dc572356d4__0']
                sens.append(dict(model=model,arm=arm,extreme_U=float(np.mean(ext)),other99_U=float(np.mean(list(scene_values(other).values())))))
    # Descriptive OOF curves use whole-tie score groups; never change deployment rules.
    descript=[];aurc=[]
    for model in PLAN['models']:
        raw=[r for r in brows if r['model']==model];eligible=[r for r in raw if r['B_executed']];n=len(eligible)
        for kind in ['score','risk']:
            values=sorted(set(r[kind+'_value'] for r in eligible),reverse=kind=='score');previous=0.;area=0.
            for value in values:
                rule=dict(mode='threshold',threshold=value)
                rr=[derive(r,rule,kind,kind+'_veto') for r in raw];k=sum(r['executed'] for r in rr);cats=sum(r['U']<-.5 for r in rr);cov=k/n if n else 0.;risk=cats/k if k else None
                if risk is not None:area+=risk*(cov-previous);previous=cov
                a=np.sort(list(scene_values(rr).values()));descript.append(dict(model=model,kind=kind,coverage=cov,overall_swap_rate=k/len(raw),cat_executed=risk,cat_all=cats/len(raw),mean_U=float(a.mean()),worst5=float(a[:5].mean()),descriptive_only=True))
            aurc.append(dict(model=model,kind=kind,catastrophic_AURC=area,convention='whole-tie groups, right-end step integral sum risk_at_group*delta_coverage; no execution risk undefined'))
    summary=dict(main=summaries,paired=paired,main_curves=curves,perfect_veto=perfect,Top1_risk_diagnostics=diagnostics,WF_extreme_sensitivity=sens,descriptive_AURC=aurc,operating_points=thresholds['primary'],exploratory=True,contract=contract())
    write(RESULT/'tables/summary.json',summary)
    for name,rr in [('decisions.csv',decisions),('main.csv',summaries),('paired.csv',paired),('main_curves.csv',curves),('descriptive_curves.csv',descript),('risk_train_Top1.csv',training),('risk_OOF_Top1.csv',top1),('risk_all_action_diagnostics.csv',actiondiag),('risk_samples.csv',riskcounts),('WF_extreme_sensitivity.csv',sens),('perfect_veto.csv',perfect)]:export(name,rr)
    text='# 独立风险veto：实验结果\n\n所有训练在48329服务器CPU完成；冻结B排序，风险模块只否决Top1。Val100探索性结果。完整nested隔离与inner锁定阈值；outer不重新匹配执行率。\n\n|模型|方法|U(mm)|95%CI(mm)|B-swap retention|overall swap|cat/executed|cat/all|worst5(mm)|beneficial retention|\n|---|---|---:|---|---:|---:|---:|---:|---:|---:|\n'
    for r in summaries:
        pct=lambda x:'NA' if x is None else f'{x*100:.2f}%'
        text+=f"|{r['model']}|{r['arm']}|{r['mean_U']*1000:+.3f}|[{r['CI95'][0]*1000:+.3f},{r['CI95'][1]*1000:+.3f}]|{pct(r['B_swap_retention'])}|{pct(r['overall_swap_rate'])}|{pct(r['cat_executed'])}|{pct(r['cat_all'])}|{r['worst5']*1000:+.3f}|{pct(r['beneficial_retention'])}|\n"
    text+='\n## 配对比较\n\n'
    for r in paired:text+=f"- {r['model']} {r['first']}−{r['second']}: ΔU={r['delta_mean_U']*1000:+.3f}mm, CI[{r['CI95'][0]*1000:+.3f},{r['CI95'][1]*1000:+.3f}], 执行率差={r['overall_swap_rate_gap']*100:+.2f}个百分点，2mm非劣={r['noninferiority_2mm']}。\n"
    text+='\n## Perfect catastrophic-Top1 veto diagnostic\n\n'
    for r in perfect:text+=f"- {r['model']}: U={r['mean_U']*1000:+.3f}mm, ΔU={r['delta_U']*1000:+.3f}mm, worst5={r['worst5']*1000:+.3f}mm。描述性诊断，不是方法性能/收益上界。\n"
    text+='\n## 风险泛化诊断\n\n'
    for r in diagnostics:text+=f"- {r['model']} {r['part']}: Top1 n={r['n']}, catastrophic={r['positive']}, 独立危险scenes={r['positive_scenes'] if r['n'] else 0}, AUC={r['AUC']}, AP={r['AP']}。\n"
    text+='\n## 校准决策点\n\n'
    for r in thresholds['primary']:text+=f"- {r['model']} outer fold {r['fold']}: retention目标={r['target_retention']:.0%}, inner risk实际={r['risk_inner']['retention']}, inner score实际={r['score_inner']['retention']}, inner catastrophe {r['B_inner']['cat_count']}→{r['risk_inner']['cat_count']}。\n"
    text+='\n## WF极端scene敏感性\n\n'
    for r in sens:text+=f"- {r['arm']}: extreme={r['extreme_U']*1000:+.3f}mm, 其余99={r['other99_U']*1000:+.3f}mm。\n"
    text+='\n## 解读边界\n\n主曲线使用inner锁定阈值，outer实际执行率差异需保留。描述性OOF曲线/AURC不得用于选阈值。全action风险分类与真正Top1危险识别分开报告；少量独立catastrophic scenes限制统计判断。置信区间以scene为单位、先平均seeds，条件于已拟合模型。若风险模块只减少执行且收益归因不清，不能声称风险信息增益；若校准域无危险Top1，预定主规则回退B，不事后调阈值。\n'
    (ROOT/'实验结果.md').write_text(text,encoding='utf-8');print('REPORT_COMPLETE',flush=True)
if __name__=='__main__':main()
