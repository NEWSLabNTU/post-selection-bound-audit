from core import *
from scipy.special import expit
import csv,itertools,math
helpers=legacy_module('report');diagnostic=helpers.diagnostic;ci=helpers.ci;scene_values=helpers.scene_values;summarize=helpers.summarize
def export(name,rows):
    p=RESULT/'tables'/name;p.parent.mkdir(parents=True,exist_ok=True)
    if not rows:return
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with p.open('w',encoding='utf-8',newline='') as h:
        w=csv.DictWriter(h,fields);w.writeheader();w.writerows(rows)
def derive(r,rule,kind,arm,q=None):
    yes=r['B_executed'] and (rule is None or oldcal.accepted(r[kind+'_value'],rule,kind));index=r['action_index'] if yes else None;k=OLD['K'][r['model']];n=PANEL['native_N'][r['model']][r['scene_id']]
    chosen=list(range(k)) if index is None else sorted(set(range(k))-{index//(n-k)}|{k+index%(n-k)})
    assert len(chosen)==len(set(chosen))==k
    return dict(**r,arm=arm,target_retention=q,executed=bool(yes),U=r['B_U'] if yes else 0.,deployed_action_index=index,deployed_subset=chosen)
def main():
    th=read(RESULT/'thresholds.json');assert th['contract']==contract() and not th['outer_test_labels_used'];ch=read(RESULT/'checkpoint_choices.json')
    original=list(csv.DictReader((BASE/'results/tables/per_scene.csv').open(encoding='utf-8-sig')));baseline=[r for r in original if r['objective']=='B'];rows=[];curves=[];top=[];support=[];action=[];fit=[]
    for model in PLAN['models']:
        for f in range(5):
            for seed in PLAN['seeds']:
                s=PANEL['splits'][str(f)]
                for arm in PLAN['arms']:
                    p=risksource(arm,'outer',model,f,seed);meta=verifyrisk(p,arm);step=ch['outer_steps'][arm][model][str(f)]
                    op=next(x for x in th['primary'] if (x['arm'],x['model'],x['fold'])==(arm,model,f));grid=[x for x in th['grid'] if (x['arm'],x['model'],x['fold'])==(arm,model,f)]
                    if arm!='R0':support.extend(dict(**v,arm=arm,model=model,fold=f,seed=seed,part='outertrain') for v in read(p/'training_support.json'))
                    else:
                        # R0 gets exactly the same cross-fitted-policy support diagnostic, no fitting changes.
                        from importlib.util import spec_from_file_location,module_from_spec
                        spec=spec_from_file_location('currentworker',ROOT/'worker.py');worker=module_from_spec(spec);spec.loader.exec_module(worker)
                        for sid in s['outer_train']:
                            score,proof=worker.side_channel('outer',model,f,seed,sid,s['outer_train'],[]);d=gain(model,sid);n=len(d);ix=int(score.argmax()) if n and score.max()>0 else None
                            support.append(dict(arm=arm,model=model,fold=f,seed=seed,part='outertrain',scene_id=sid,cat_actions=int((d<-.5).sum()),near_cat_actions=None,cat_probability_mass=float(np.mean(d<-.5)) if n else 0.,crossfit_Top1_index=ix,crossfit_Top1_cat=bool(ix is not None and d[ix]<-.5),crossfit_Top1_D=None if ix is None else float(d[ix]),crossfit_B_exec=ix is not None))
                    for sid in s['outer_train']:
                        score,bstep,bmeta=bscores('calibration',model,f,seed,sid,next(k for k,g in enumerate(groups(f)) if sid in g));ix,_=subset(score,PANEL['native_N'][model][sid],OLD['K'][model]);rs=npz(p/str(step)/'train'/(sid+'.npz'))['scores'];d=gain(model,sid)
                        if ix is not None:fit.append(dict(arm=arm,model=model,fold=f,seed=seed,scene_id=sid,part='train_crossfit_B',cat=bool(d[ix]<-.5),risk_logit=float(rs[ix]),risk_value=float(expit(rs[ix])),B_U=float(d[ix])))
                    for sid in s['outer_test']:
                        b,bstep,bmeta=bscores('outer',model,f,seed,sid);rs=npz(p/str(step)/'val'/(sid+'.npz'))['scores'];d=gain(model,sid);ix,ss=subset(b,PANEL['native_N'][model][sid],OLD['K'][model]);u=0. if ix is None else float(d[ix]);saved=next(r for r in baseline if (r['model'],int(r['fold']),int(r['seed']),r['scene_id'])==(model,f,seed,sid));assert abs(u-float(saved['U']))<1e-8
                        raw=dict(model=model,fold=f,seed=seed,scene_id=sid,B_step=bstep,risk_step=step,action_index=ix,B_executed=ix is not None,B_U=u,J0=float(saved['J0']),score_value=None if ix is None else float(b[ix]),risk_value=None if ix is None else float(expit(rs[ix])),risk_logit=None if ix is None else float(rs[ix]),original_subset=ss)
                        if arm=='R0':rows.append(derive(raw,None,None,'B'))
                        rows.append(derive(raw,op['risk_rule'],'risk',arm));rows.append(derive(raw,op['score_rule'],'score',arm+'_score_control'))
                        for v in grid:
                            curves.append(derive(raw,v['risk_rule'],'risk',arm,v['target_retention']));curves.append(derive(raw,v['score_rule'],'score',arm+'_score_control',v['target_retention']))
                        if ix is not None:top.append(dict(**raw,arm=arm,cat=u<-.5,part='OOF'))
                        action.append(dict(arm=arm,model=model,fold=f,seed=seed,scene_id=sid,**diagnostic([dict(scene_id=sid,cat=bool(z),risk_logit=float(t)) for z,t in zip(d<-.5,rs)],'risk_logit')))
    summary=[];paired=[];curve_summary=[];dd=[];sensitivity=[]
    allarms=['B']+PLAN['arms']+[a+'_score_control' for a in PLAN['arms']]
    calibration=[dict(**r,cat=r['B_U']<-.5,part='calibration') for r in read(RESULT/'calibration_top1.json') if r['action_index'] is not None]
    for model in PLAN['models']:
        for arm in allarms:summary.append(dict(model=model,arm=arm,**summarize([r for r in rows if (r['model'],r['arm'])==(model,arm)])))
        comparisons=[('R1','R0'),('R1','R-sham'),('R-sham','R0')]+[(a,a+'_score_control') for a in PLAN['arms']]+[(a,'B') for a in PLAN['arms']]
        for a,b in comparisons:
            rr=[r for r in rows if (r['model'],r['arm'])==(model,a)];zz=[r for r in rows if (r['model'],r['arm'])==(model,b)];x=scene_values(rr);z=scene_values(zz);delta=np.array([x[s]-z[s] for s in sorted(x)]);gap=float(np.mean([r['executed'] for r in rr])-np.mean([r['executed'] for r in zz]))
            paired.append(dict(model=model,first=a,second=b,delta_mean_U=float(delta.mean()),CI95=ci(delta),overall_swap_rate_gap=gap,near_outer_coverage=abs(gap)<=PLAN['near_outer_coverage_gap_pp']/100))
            danger=[sid for sid in sorted(x) if any(r['B_U']<-.5 for r in rr if r['scene_id']==sid)]
            for sid in danger:sensitivity.append(dict(model=model,first=a,second=b,excluded_danger_scene=sid,excluded_scene_delta=x[sid]-z[sid],remaining99_delta=float(np.mean([x[t]-z[t] for t in x if t!=sid])),descriptive_only=True))
        for arm in PLAN['arms']:
            for part,rr in [('train_crossfit_B',fit),('calibration',calibration),('OOF',top)]:
                rr=[r for r in rr if r['model']==model and r['arm']==arm];dd.append(dict(model=model,arm=arm,part=part,scope='pooled_raw_logit',**diagnostic(rr,'risk_logit')))
                for f in range(5):dd.append(dict(model=model,arm=arm,part=part,scope='within_fold_raw_logit',fold=f,**diagnostic([r for r in rr if r['fold']==f],'risk_logit')))
            for actualarm in [arm,arm+'_score_control']:
                for q in PLAN['retention_grid']:curve_summary.append(dict(model=model,arm=actualarm,target_retention=q,**summarize([r for r in curves if (r['model'],r['arm'],r['target_retention'])==(model,actualarm,q)])))
    # Exact R0 operating decisions must agree with old report, not just aggregate U.
    prev=list(csv.DictReader((PREV/'results/tables/decisions.csv').open(encoding='utf-8')))
    for r in rows:
        if r['arm'] not in ['B','R0','R0_score_control']:continue
        oldarm={'B':'B','R0':'risk_veto','R0_score_control':'score_veto'}[r['arm']];p=next(t for t in prev if (t['model'],int(t['fold']),int(t['seed']),t['scene_id'],t['arm'])==(r['model'],r['fold'],r['seed'],r['scene_id'],oldarm));assert r['executed']==(p['executed']=='True') and abs(r['U']-float(p['U']))<1e-10
    write(RESULT/'tables/summary.json',dict(main=summary,paired=paired,Top1_diagnostics=dd,main_curves=curve_summary,sensitivity=sensitivity,operating_points=th['primary'],contract=contract(),R0_exact_decision_reproduction=True,exploratory=True))
    for n,a in [('decisions.csv',rows),('main.csv',summary),('paired.csv',paired),('main_curves.csv',curve_summary),('Top1_diagnostics.csv',dd),('risk_OOF_Top1.csv',top),('risk_train_crossfit_Top1.csv',fit),('training_support.csv',support),('all_action_OOF_per_scene.csv',action),('danger_scene_sensitivity.csv',sensitivity)]:export(n,a)
    text='# Selection-conditioned risk：实验结果\n\nVal100探索性 R0 / R-sham / R1；全部模型训练在48329服务器CPU。新增危险开发数据独立管理，未混入本表，未使用confirmation。D是trajectory prediction ADE恶化，不是驾驶安全风险。\n\n|模型|方法|U(mm)|95%CI(mm)|overall swap|cat次数|cat/executed|worst5(mm)|beneficial retention|\n|---|---|---:|---|---:|---:|---:|---:|---:|\n'
    pct=lambda v:'NA' if v is None else f'{v*100:.2f}%'
    for r in summary:
        if r['arm'].endswith('control'):continue
        text+=f"|{r['model']}|{r['arm']}|{r['mean_U']*1000:+.3f}|[{r['CI95'][0]*1000:+.3f},{r['CI95'][1]*1000:+.3f}]|{pct(r['overall_swap_rate'])}|{r['cat_count']}|{pct(r['cat_executed'])}|{r['worst5']*1000:+.3f}|{pct(r['beneficial_retention'])}|\n"
    text+='\n配对差异（scene bootstrap；先平均3seeds）：\n\n'
    for r in paired:text+=f"- {r['model']} {r['first']}−{r['second']}: ΔU={r['delta_mean_U']*1000:+.3f}mm，CI[{r['CI95'][0]*1000:+.3f},{r['CI95'][1]*1000:+.3f}]，实际执行率差{r['overall_swap_rate_gap']*100:+.2f}pp，相近coverage={r['near_outer_coverage']}。\n"
    text+='\nTop1风险识别（原始logit；不是校准概率）：\n\n'
    for r in dd:
        if r['scope']=='pooled_raw_logit':text+=f"- {r['model']} {r['arm']} {r['part']}: n={r['n']}，cat={r['positive']}，独立危险scene={r.get('positive_scenes',0)}，AUC={r['AUC']}，AP={r['AP']}。\n"
    text+='\n解释限制：危险scene数量及近Top危险监督见training_support.csv；未增加新的独立scene。R1仅改变同一scene内权重，不能创造危险监督。B20/40是严格隔离的固定100-step小数据策略代理，B60/80采用原nested协议；代理分布与最终B80并不完全相同。所有主阈值在inner选择，outer无重新匹配。单scene敏感性不改主表。阴性结果不能直接证明表征或架构不足。\n'
    (ROOT/'实验结果.md').write_text(text,encoding='utf-8');print('REPORT_COMPLETE',len(rows),flush=True)
if __name__=='__main__':main()
