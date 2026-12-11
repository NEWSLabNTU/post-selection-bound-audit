"""Recording-level paired inference, frozen reporting and exploratory limits."""
from common import *
import csv,math
import numpy as np
def interval(x):
 from scipy.stats import t
 x=np.asarray(x,dtype=np.float64);assert len(x)>1;sd=float(x.std(ddof=1));se=sd/math.sqrt(len(x));h=float(t.ppf(.975,len(x)-1))*se
 return dict(N=len(x),mean=float(x.mean()),SD=sd,CI95=[float(x.mean()-h),float(x.mean()+h)])
def trim(x):
 x=np.sort(np.asarray(x));k=int(len(x)*.1);return float(x[k:len(x)-k].mean()) if k else float(x.mean())
def catastrophic_bound(events,n):
 from scipy.stats import beta
 return float(beta.ppf(.95,events+1,n-events)) if events<n else 1.
def main():
 verify_registration();p=read(ROOT/'plan.json');assert all(read(ROOT/(m+'_evaluation_complete.json'))['passed'] for m in p['models']);summary=[];contrasts=[];pergroup=[];seed_results=[];step_rows=[]
 for name in p['models']:
  rr=[read(ROOT/'evaluation'/name/q['scene_id']/'complete.json') for q in p['queue']];groups=p['groups'];data={};condition={}
  for size in ['old',20,40,64]:
   vals=[];cond=[];condgroups=[];baseline=[];selected=[];g1=[];oracle=[];execs=[];cats=[];events=0;metric_groups={key:[] for key in ['minADE','minFDE','MR','top1_FDE','MR1']};baseline_groups={key:[] for key in metric_groups}
   for group in groups:
    windows=[r for r in rr if r['group']==group];chosen=[(r,r['old_policies'] if size=='old' else [z for z in r['policies'] if z['size']==size]) for r in windows]
    windowU=[float(np.mean([z['U'] for z in pol])) for r,pol in chosen];u=float(np.mean(windowU));vals.append(u);baseline.append(float(np.mean([r['J0'] for r in windows])));selected.append(baseline[-1]-u)
    pergroup.append(dict(model=name,size=size,group=group,windows=len(windows),truncated=sum(r['truncated'] for r in windows),U=u,J0=baseline[-1]))
    eligible=[(r,pol) for r,pol in chosen if r['truncated']]
    if eligible:cond.append(float(np.mean([np.mean([z['U'] for z in pol]) for r,pol in eligible])));condgroups.append(group)
    events+=int(any(z['U']<-.5 for r,pol in chosen for z in pol))
    for key in metric_groups:
     metric_groups[key].append(float(np.mean([np.mean([z['metrics'][key] for z in pol]) for r,pol in chosen])));baseline_groups[key].append(float(np.mean([r['baseline'][key] for r in windows])))
    if size!='old':g1.append(float(np.mean([pol[0]['G1'] for r,pol in chosen])))
    for r,pol in chosen:
     for z in pol:
      cats.append(z['U']<-.5);execs.append(z['action_index'] is not None)
      if size!='old':oracle.extend([z['oracle_percentile']] if z['oracle_percentile'] is not None else [])
   data[size]=np.array(vals);condition[size]=dict(groups=condgroups,summary=interval(cond) if len(cond)>1 else None)
   stats=interval(vals);stats.update(model=name,size=size,trimmed10_each_side=trim(vals),worst5=float(np.sort(vals)[:math.ceil(.05*len(vals))].mean()),worst10=float(np.sort(vals)[:math.ceil(.1*len(vals))].mean()),baseline_ADE=float(np.mean(baseline)),selected_ADE=float(np.mean(selected)),relative_improvement=float(np.mean(vals)/np.mean(baseline)),catastrophic_recordings=events,catastrophic_recording_fraction=events/len(groups),catastrophic_recording_upper95=catastrophic_bound(events,len(groups)),catastrophic_per_policy_window=float(np.mean(cats)),catastrophic_per_executed=float(np.sum(cats)/np.sum(execs)) if np.sum(execs) else None,overall_swap_rate=float(np.mean(execs)),conditional_truncated=condition[size],supplemental={key:dict(baseline=float(np.mean(baseline_groups[key])),selected=float(np.mean(metric_groups[key]))) for key in metric_groups})
   if size!='old':stats.update(oracle_percentile=float(np.mean(oracle)) if oracle else None,oracle_capture=float(np.mean(vals)/np.mean(g1)) if np.mean(g1)>0 else None,beneficial_policy_fraction=float(np.mean([z['U']>1e-5 for r in rr for z in r['policies'] if z['size']==size])))
   summary.append(stats)
   if size!='old':
    for seed in p['seeds']:
     uu=[float(np.mean([z['U'] for r in rr if r['group']==g for z in r['policies'] if z['size']==size and z['seed']==seed])) for g in groups];s=interval(uu);s.update(model=name,size=size,seed=seed);seed_results.append(s)
    stats['positive_seed_means']=sum(s['mean']>0 for s in seed_results if s['model']==name and s['size']==size)
  for a,b,role in [(64,40,'primary_expansion'),(64,20,'secondary_long_range'),(40,20,'descriptive'),(64,'old','auxiliary_retraining')]:
   st=interval(data[a]-data[b]);st.update(model=name,larger=a,smaller=b,role=role,paired_recordings=True,passed=st['CI95'][0]>0);contrasts.append(st)
  for f in range(5):
   gs=p['outer_splits'][str(f)]['test']
   for size in p['sizes']:
    uu=[v['U'] for v in pergroup if v['model']==name and v['size']==size and v['group'] in gs];stats=interval(uu);stats.update(model=name,fold=f,size=size);write(ROOT/'tables/folds'/f'{name}_{f}_{size}.json',stats)
 choices=read(ROOT/'selected_steps.json')
 for c in choices['choices']:
  for seed in p['seeds']:
   q=ROOT/'results/refit'/c['model']/str(c['fold'])/str(c['size'])/'all'/str(seed)/'complete.json';m=read(q)
   step_rows.append(dict(model=c['model'],fold=c['fold'],size=c['size'],seed=seed,step=c['step'],epochs=m['epochs'],train_windows=m['all_train_windows'],legal_windows=m['legal_train_windows'],actions=m['legal_actions'],action_exposures=m['action_exposures'],inner_fold_argmax=[r['step'] for r in c['diagnostic_inner_argmax']]))
 main_pass=all(c['passed'] for c in contrasts if c['role']=='primary_expansion');value_pass=all(r['CI95'][0]>0 for r in summary if r['size']==64)
 result=dict(summary=summary,contrasts=contrasts,seed_results=seed_results,steps=step_rows,joint_expansion_signal=main_pass,joint_development_positive_U=value_pass,confirmation_opened=False,scientific_status='exploratory',main_test='paired64-40 both CI lower>0',secondary_never_replaces_main=True,CI_conditioning='recording sampling conditional on fitted CV models; excludes full refit randomness and not a heavy-tail coverage guarantee',UniTraj_executed=False)
 result['criterion_registry']=dict(development_joint_positive_U=dict(passed=value_pass,roles=['previous_development_positive_utility_gate','current_64_recording_value_criterion'],same_CI_same_joint_criterion=True,independent_evidence_count=1,rule='SF and WF size64 recording mean U CI lower>0'),expansion_joint_64_vs_40=dict(passed=main_pass,distinct_question=True))
 result['WF_feature_scope']='184D includes SF-derived frozen motion/VAE information; possible backbone-feature mismatch is untested, not a demonstrated cause or SF-special conclusion'
 write(ROOT/'RESULTS.json',result)
 for filename,rows in [('recording_utilities.csv',pergroup),('selected_steps.csv',step_rows)]:
  q=ROOT/'tables'/filename;q.parent.mkdir(parents=True,exist_ok=True)
  with q.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 lines=['# SF/WF独立训练recording规模学习曲线（探索性）','','主指标：全窗口seed平均→recording内平均→80recordings等权；20个封存recordings未访问；未执行UniTraj。旧A的15policy均值为辅助，各新组3seed均值；原SF/WF frozen native K18/K19、184D、MLP、loss与决策规则保持。','','|模型|训练recordings|mean U(mm)|95% recording tCI(mm)|trimmed U(mm)|worst5(mm)|灾难recordings|','|---|---|---:|---|---:|---:|---:|']
 for r in summary:lines.append(f"|{r['model']}|{r['size']}|{r['mean']*1000:.3f}|[{r['CI95'][0]*1000:.3f}, {r['CI95'][1]*1000:.3f}]|{r['trimmed10_each_side']*1000:.3f}|{r['worst5']*1000:.3f}|{r['catastrophic_recordings']}/80|")
 lines+=['','|模型|对比|配对mean ΔU(mm)|95% CI(mm)|角色|','|---|---|---:|---|---|']
 for r in contrasts:lines.append(f"|{r['model']}|{r['larger']}−{r['smaller']}|{r['mean']*1000:.3f}|[{r['CI95'][0]*1000:.3f}, {r['CI95'][1]*1000:.3f}]|{r['role']}|")
 lines+=['',f'预注册联合扩量判据：{main_pass}；64组联合正收益开发判据：{value_pass}。二者回答不同问题；secondary64-20不能替代main64-40；不通过可能是区间宽/检验力不足，不能推出平台或学不到。','', '每规模的inner选择在4fold OOF raw recording U上平均3seed后选择；20组val约5个recordings，noise可能影响stopping。详见RESULTS与selected_steps.csv的fold/seed step、等效epochs、actions曝光和inner折argmax分散。','', '等效epoch=update：本轮每update遍历全部合法训练窗口，窗口等权；非截断窗口不产生loss但作为评价中的结构性U0保留。所有994个窗口原生baseline兼容性已单独验证。前端全部为未见新80recordings的old frozen donors，所以只研究selector的数据增量，不代表端到端前端也获得了更多训练数据。','', 'CI条件于已拟合CV模型，recording抽样不确定性不包含模型全流程训练随机性；同fold共享模型/重叠训练集与重尾也限制名义覆盖。另列各seed与fold，不能把3seed或5fold当独立样本。旧A与新A同时改变来源/同分布性等因素，只作辅助。','', 'SF单模式；WFTop1 ADE训练/选步与主评估固定。minADE@概率Top6/minFDE@6/MR@6只补充，3秒30帧、最终距离2m；不据补充指标改主张。catastrophic指ADE-harm D<−0.5m；recording事件按任一该组seed/window命中计数，不等于独立dangerous episode数量或驾驶安全风险。','', '已知pilot均值/方差在注册前可见，因此研究是探索性。+10mm只是规划效应。无论本轮结果如何，不自动打开封存集、增加方法自由度或切到SF单模型确认。']
 lines+=['','判据复用说明：development_joint_positive_U同时对应此前开发正收益门槛与本轮64组价值判据，共用同一组CI、同一次联合判断，不是两次独立检验或两份证据。','', 'WF解释边界：184D含SF衍生的冻结motion/VAE未来预测；若WF表现不佳，这种feature/backbone匹配程度属于候选解释。本轮未消融，不能直接归因或推断UniTraj表现。']
 (ROOT/'实验结果.md').write_text('\n'.join(lines),encoding='utf-8')
 import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
 fig,axes=plt.subplots(1,2,figsize=(10,4),sharex=True)
 for ax,name in zip(axes,p['models']):
  rs=[r for r in summary if r['model']==name and r['size']!='old'];ys=np.array([r['mean'] for r in rs])*1000;lo=ys-np.array([r['CI95'][0] for r in rs])*1000;hi=np.array([r['CI95'][1] for r in rs])*1000-ys
  ax.errorbar([r['size'] for r in rs],ys,yerr=[lo,hi],fmt='o-',capsize=4);ax.axhline(0,color='gray',linewidth=1);ax.set_title(name);ax.set_xlabel('Training recordings');ax.set_ylabel('OOF all-window U (mm)');ax.set_xticks([20,40,64]);ax.grid(alpha=.2)
 fig.tight_layout();fig.savefig(ROOT/'learning_curve.png',dpi=160);fig.savefig(ROOT/'learning_curve.svg');plt.close(fig)
 write(ROOT/'ACCEPTANCE.json',dict(passed=True,per_model_windows=994,independent_development_recordings=80,inner_trajectories=360,refits=90,sealed_access=False,UniTraj_executed=False,source_registration=sha(ROOT/'REGISTRATION.json'),all_controls_unmodified=True))
 print('REPORT_COMPLETE','joint_expansion',main_pass,'joint_value',value_pass,flush=True)
if __name__=='__main__':main()
