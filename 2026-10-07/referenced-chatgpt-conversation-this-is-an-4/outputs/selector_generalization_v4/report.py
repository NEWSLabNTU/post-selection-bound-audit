"""Policy-replicate averaging then scene means and recording cluster uncertainty."""
import math,csv
from common import *
def summarize(rows,arm):
 import numpy as np
 plan=read(ROOT/'plan.json');values=[];groups=[];j0=[];metrics0=[];metricss=[];allactions=[]
 for r in rows:
  pp=[p for p in r['policies'] if p['objective']==arm];assert len(pp)==15
  values.append(np.mean([p['D'] for p in pp]));groups.append(r['group']);j0.append(r['baseline']['primary_J']);allactions.extend(pp)
  metrics0.append(r['baseline']);metricss.append({k:float(np.mean([p['metrics'][k] for p in pp])) for k in ['top1_FDE','MR1','minADE','minFDE','MR']})
 u=np.asarray(values);n=len(u);trim=int(math.floor(.1*n));ss=np.sort(u);cluster=sorted(set(groups));rng=np.random.default_rng(plan['bootstrap_seed']);sums=np.array([sum(v for v,g in zip(u,groups) if g==c) for c in cluster]);counts=np.array([groups.count(c) for c in cluster]);pick=rng.integers(0,len(cluster),size=(10000,len(cluster)));boots=sums[pick].sum(1)/counts[pick].sum(1);policy_u=np.array([p['D'] for p in allactions]);executed=np.array([p['executed'] for p in allactions]);cats=policy_u<-.5
 return dict(N_scenes=n,N_recordings=len(cluster),mean_U_m=float(u.mean()),relative_ADE_improvement=float(u.mean()/np.mean(j0)),baseline_ADE_m=float(np.mean(j0)),selected_ADE_m=float(np.mean(j0)-u.mean()),trimmed_mean_U_m=float(ss[trim:n-trim].mean() if trim else ss.mean()),worst5_U_m=float(ss[:math.ceil(.05*n)].mean()),worst10_U_m=float(ss[:math.ceil(.1*n)].mean()),recording_cluster_bootstrap_CI95_m=np.quantile(boots,[.025,.975]).tolist(),scene_avg_beneficial_ratio=float((u>1e-5).mean()),scene_avg_neutral_ratio=float((abs(u)<=1e-5).mean()),scene_avg_worsened_ratio=float((u<-1e-5).mean()),policy_action_beneficial_ratio=float((policy_u>1e-5).mean()),overall_swap_rate=float(executed.mean()),catastrophic_per_all_scene_policy=float(cats.mean()),catastrophic_per_executed=float(cats.sum()/executed.sum()) if executed.sum() else None,catastrophic_unique_scenes=sum(any(p['catastrophic'] for p in r['policies'] if p['objective']==arm) for r in rows),perfect_all_negative_Top1_veto_mean_U_m=float(np.maximum(policy_u,0).mean()),perfect_catastrophic_Top1_veto_mean_U_m=float(np.where(cats,0,policy_u).mean()),supplemental={k:dict(baseline=float(np.mean([m[k] for m in metrics0])),selected=float(np.mean([m[k] for m in metricss]))) for k in ['top1_FDE','MR1','minADE','minFDE','MR']},native_modes=rows[0]['native_mode_count'],confirmation=False,natural_distribution_claim=False)
def main():
 register();tm=read(ROOT/'teacher_manifest.json');data={};technical={}
 for name in ['SF','WF']:
  assert read(ROOT/f'evaluation_{name}_complete.json')['complete'];rr=[read(ROOT/'evaluation'/name/q['scene_id']/'complete.json') for q in tm['cohort']];technical[name]=[r for r in rr if r['status']!='passed'];data[name]=[r for r in rr if r['status']=='passed']
 matched={r['scene_id'] for r in data['SF']} & {r['scene_id'] for r in data['WF']};table=[];policytable=[]
 for cohort in ['native_evaluable','matched']:
  for name in ['SF','WF']:
   rr=data[name] if cohort=='native_evaluable' else [r for r in data[name] if r['scene_id'] in matched]
   for arm in ['A','B']:
    if not rr:continue
    stats=summarize(rr,arm);table.append(dict(cohort=cohort,model=name,objective=arm,**stats))
    for fold in range(5):
     for seed in [20261006,20261007,20261008]:
      ps=[next(p for p in r['policies'] if (p['objective'],p['fold'],p['seed'])==(arm,fold,seed)) for r in rr];u=[p['D'] for p in ps];policytable.append(dict(cohort=cohort,model=name,objective=arm,fold=fold,seed=seed,mean_U_m=sum(u)/len(u),catastrophic_count=sum(p['catastrophic'] for p in ps),executed_count=sum(p['executed'] for p in ps),N=len(u)))
 write(ROOT/'results/summary.json',dict(table=table,policy_table=policytable,technical_exclusions=technical,matched_scenes=sorted(matched),no_training=True,confirmation_sealed=True))
 with (ROOT/'results/policy_results.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(policytable[0]));w.writeheader();w.writerows(policytable)
 gate=read(ROOT/'sample_size_gate.json');d=read(ROOT/'remaining/audit.json');text=['本轮目的：跨距离Top-K backbone的fixed-budget downstream-conditioned agent selection泛化诊断；数据消融须满足独立样本门槛。','',f'冻结模型只读评估：原v3 WF可评估64 scenes；同场景SF/WF交集{len(matched)}。SF原生单模式，WF概率Top6；3秒30帧，MR=最终误差>2m。全部15 policies先场景内平均；不当作15倍独立样本。','', '|模型|方法|N/recordings|baseline ADE(m)|mean U(mm)|trimmed U(mm)|worst5 U(mm)|cluster CI(mm)|','|---|---|---|---|---|---|---|---|']
 for r in table:
  if r['cohort']!='matched':continue
  ci=r['recording_cluster_bootstrap_CI95_m'];text.append(f"|{r['model']}|{r['objective']}|{r['N_scenes']}/{r['N_recordings']}|{r['baseline_ADE_m']:.6f}|{r['mean_U_m']*1000:.3f}|{r['trimmed_mean_U_m']*1000:.3f}|{r['worst5_U_m']*1000:.3f}|[{ci[0]*1000:.3f},{ci[1]*1000:.3f}]|")
 text+=['','A=原inner-stopped BCE2RankNet强对照；B=Listwise。Cohort为开发队列的技术可评估子集，不是自然分布confirmation。CI只作recording聚类描述性不确定性。','', '补充预测指标：','', '|模型/方法|modes|minADE baseline→selected|minFDE baseline→selected|MR baseline→selected|','|---|---|---|---|---|']
 for r in table:
  if r['cohort']!='matched':continue
  s=r['supplemental'];text.append(f"|{r['model']}/{r['objective']}|{r['native_modes']}|{s['minADE']['baseline']:.6f}→{s['minADE']['selected']:.6f}|{s['minFDE']['baseline']:.6f}→{s['minFDE']['selected']:.6f}|{s['MR']['baseline']:.4f}→{s['MR']['selected']:.4f}|")
 text+=['',f"D剩余池审计：{d['raw_metadata_candidates']} metadata candidates，统一排除所有{d['all_previous_attempts']}次既往尝试的±60秒扩展窗口后，剩余{d['remaining_queue']}个注册窗口。理由：{d['stopping_reason']}。确认池3个recordings内容继续封存。此结论不等于全部nuPlan-val耗尽。",'',f"独立危险监督仍为v3的{gate['available_new_episodes']}个episode/{gate['available_dangerous_recordings']}个recording；不开展三组训练。5个episode仅资源节点；未来样本量根据30pp配对召回改善与统计精度规划。",'', 'SF技术失败记录、每policy/fold/seed、两种veto反事实诊断、每scene原始完整轨迹、fingerprints和重复/order/native sanity均随报告保存；没有更新selector/risk/motion/trajectory模型。']
 (ROOT/'实验结果.md').write_text('\n'.join(text),encoding='utf-8');print('REPORT_COMPLETE',len(matched),[(r['model'],r['objective'],r['mean_U_m']) for r in table if r['cohort']=='matched'],flush=True)
if __name__=='__main__':main()
