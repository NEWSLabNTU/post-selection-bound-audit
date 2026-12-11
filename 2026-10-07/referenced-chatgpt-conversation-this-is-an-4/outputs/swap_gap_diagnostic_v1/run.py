"""CPU checkpoint replay, gated post-hoc swap gap decomposition. No backbone import."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_NUM_THREADS']='2'
os.environ['MKL_NUM_THREADS']='2'
import sys,json,hashlib,csv,math,time,itertools
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy import stats
import torch

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'data_size_learning_curve_v1'
sys.path.insert(0,str(SOURCE))
from shared_ranker import ranker
TOL=1e-9

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,x):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 tmp=p.with_suffix('.partial');tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8');tmp.replace(p)
def table(name,rows):
 if not rows:return
 p=ROOT/'tables'/name;p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ci(a):
 a=np.asarray(a,np.float64);n=len(a)
 if not n:return dict(n=0,mean=None,lower=None,upper=None)
 mean=float(a.mean());sd=float(a.std(ddof=1)) if n>1 else None
 h=float(stats.t.ppf(.975,n-1)*sd/math.sqrt(n)) if n>1 else None
 return dict(n=n,mean=mean,SD=sd,lower=mean-h if h is not None else None,upper=mean+h if h is not None else None)
def random_max(d,m):
 v=np.sort(np.maximum(np.asarray(d,np.float64),0))[::-1];n=len(v)
 if not n:return 0.
 assert 1<=m<=n
 weight=m/n;value=0.
 for i in range(n-m+1):
  value+=weight*v[i]
  if i<n-m:weight*=(n-i-m)/(n-i-1)
 return float(value)
def components(d,score,p):
 d=np.asarray(d,np.float64);n=len(d)
 if not n:return dict(n=0,m=0,a1=None,e=0,G1=0.,U=0.,D1=0.,L_narrow=0.,L_rank=0.,L_miss=0.,L_harm=0.,gap=0.,Bm=0.,random_Bm=0.,narrow_excess=0.,topm_positive_random=0.,rank_excess=0.,topm_random_D=0.,all_random_D=0.,always_execute=0.,always_noop=0.)
 order=np.argsort(-np.asarray(score),kind='stable');a=int(order[0]);e=int(score[a]>0);m=max(1,(p*n+99)//100)
 top=d[order[:m]];g=max(0.,float(d.max()));b=max(0.,float(top.max()));d1=float(d[a]);u=e*d1;positive=max(d1,0.)
 ls=[g-b,b-positive,(1-e)*positive,e*max(-d1,0.)]
 assert min(ls)>=-TOL and abs(sum(ls)-(g-u))<=TOL
 rb=random_max(d,m);tr=float(np.maximum(top,0).mean())
 return dict(n=n,m=m,a1=a,e=e,G1=g,U=u,D1=d1,L_narrow=ls[0],L_rank=ls[1],L_miss=ls[2],L_harm=ls[3],gap=g-u,Bm=b,random_Bm=rb,narrow_excess=b-rb,topm_positive_random=tr,rank_excess=positive-tr,topm_random_D=float(top.mean()),all_random_D=float(d.mean()),always_execute=d1,always_noop=0.)
def tests():
 cases=0
 for n in range(1,9):
  d=np.array([(-1)**i*(i+1)/10 for i in range(n)])
  for m in range(1,n+1):
   exact=np.mean([max(0.,max(d[list(c)])) for c in itertools.combinations(range(n),m)])
   assert abs(exact-random_max(d,m))<TOL;cases+=1
 for d,s in [([-2.,-1.],[1.,1.]),([1.,-3.],[-1.,-2.]),([1.,-3.],[1.,2.]),([],[])]:
  for p in [1,5,10]:components(np.array(d),np.array(s),p)
 assert components(np.array([-1.,2.]),np.array([1.,1.]),1)['a1']==0
 assert components(np.array([1.]),np.array([0.]),1)['e']==0
 write(ROOT/'TESTS.json',dict(passed=True,random_subset_exhaustive_cases=cases,negative_only_noop_tie_zero_threshold=True))

def main():
 started=time.time();torch.set_num_threads(2);torch.use_deterministic_algorithms(True)
 p=read(SOURCE/'plan.json');reg=read(ROOT/'REGISTRATION.json')
 for path,h in reg['files_SHA256'].items():assert sha(ROOT/path)==h
 for path,h in reg['source_SHA256'].items():assert sha(SOURCE/path)==h
 part=read(SOURCE.parent/'data_expansion_audit_v1/NEW_DATA_PARTITION.json');sealed=set(part['sealed_confirmation_groups']);groups=set(p['groups']);assert len(groups)==80 and not groups&sealed
 assert {q['group'] for q in p['queue']}==groups and len(p['queue'])==994
 tests();bygroup={g:f for f in range(5) for g in p['outer_splits'][str(f)]['test']};choices=read(SOURCE/'selected_steps.json')['choices']
 assert 'max(0.' in (SOURCE/'train.py').read_text() and 'max(0.' in (SOURCE/'data.py').read_text()
 arrays={};infos={};gains={};evals={};gate=[];bins={};countcuts={};checkpoint_checks=[]
 for name in p['models']:
  for q in p['queue']:
   sid=q['scene_id'];folder=SOURCE/'data'/name/sid;info=read(folder/'complete.json');infos[name,sid]=info
   assert info['actions']==max(0,info['N']-info['K'])*info['K']
   path=folder/'gains.npz';assert sha(path)==info['files']['gains.npz']
   with np.load(path,allow_pickle=False) as f:d=f['D'].astype(np.float64)
   assert len(d)==info['actions'] and np.isfinite(d).all();gains[name,sid]=d
   assert abs(info['G1']-(max(0.,float(d.max())) if len(d) else 0.))<=TOL
   evals[name,sid]=read(SOURCE/'evaluation'/name/sid/'complete.json')
  for fold in range(5):
   def feature(sid):
    path=SOURCE/'data'/name/sid/f'features{fold}.npz';assert sha(path)==infos[name,sid]['files'][path.name]
    with np.load(path,allow_pickle=False) as f:x=f['X'].copy()
    assert x.shape==(infos[name,sid]['actions'],184) and np.isfinite(x).all()
    return x
   for size in p['sizes']:
    tr=set(p['outer_splits'][str(fold)]['sizes'][str(size)]['train']);te=set(p['outer_splits'][str(fold)]['test']);assert not tr&te
    trainids=sorted(q['scene_id'] for q in p['queue'] if q['group'] in tr and infos[name,q['scene_id']]['actions'])
    testids=sorted(q['scene_id'] for q in p['queue'] if q['group'] in te)
    allids=trainids+[sid for sid in testids if infos[name,sid]['actions']];lengths=[infos[name,s]['actions'] for s in allids]
    x=torch.from_numpy(np.concatenate([feature(s) for s in allids]));cuts=np.cumsum([0]+lengths)
    countcuts[name,size,fold]=np.unique(np.quantile([infos[name,s]['actions'] for s in trainids],[.25,.5,.75])).tolist()
    for seed in p['seeds']:
     folder=SOURCE/'results/refit'/name/str(fold)/str(size)/'all'/str(seed);meta=read(folder/'complete.json');step=next(c['step'] for c in choices if (c['model'],c['fold'],c['size'])==(name,fold,size));path=folder/str(step)/'ranker.pt'
     assert sha(path)==meta['files'][str(path.relative_to(SOURCE))] and set(meta['train_groups'])==tr
     decpath=folder/'decisions.json';assert sha(decpath)==meta['files'][str(decpath.relative_to(SOURCE))]
     original={r['scene_id']:r for r in read(decpath)}
     model=ranker();model.load_state_dict(torch.load(path,map_location='cpu',weights_only=True)['state_dict']);model.eval().requires_grad_(False)
     with torch.inference_mode():score=model(x).numpy()
     assert np.isfinite(score).all();scores={s:score[cuts[i]:cuts[i+1]] for i,s in enumerate(allids)}
     train_top=[float(scores[s].max()) for s in trainids];bins[name,size,fold,seed]=np.unique(np.quantile(train_top,[.2,.4,.6,.8])).tolist()
     saved={};max_forward=0.
     for sid in testids:
      s=scores.get(sid,np.empty(0,np.float32));d=gains[name,sid];idx=int(np.argmax(s)) if len(s) and s.max()>0 else None
      r=next(v for v in evals[name,sid]['policies'] if (v['size'],v['seed'])==(size,seed));old=original[sid]
      assert idx==r['action_index']==old['action_index'],('decision mismatch',name,size,seed,sid)
      assert (idx is not None)==r['executed'];u=0. if idx is None else float(d[idx])
      # Original evaluation U is independent singleton forward, not cache U.
      err=abs(u-r['U']);assert err<=p['batch_singleton_tolerance_m'];max_forward=max(max_forward,err)
      assert abs(r['G1']-infos[name,sid]['G1'])<=TOL
      arrays[name,size,seed,sid]=s;saved[sid]=s
      gate.append(dict(model=name,size=size,seed=seed,scene_id=sid,group=evals[name,sid]['group'],action_index=idx,executed=idx is not None,a1_recorded=idx is not None,cache_U=u,original_singleton_U=r['U'],U_difference=err))
     out=ROOT/'scores'/name/str(fold)/str(size)/f'{seed}.npz';out.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(out,**saved)
     checkpoint_checks.append(dict(model=name,fold=fold,size=size,seed=seed,step=step,checkpoint_SHA256=sha(path),score_file_SHA256=sha(out),max_forward_difference=max_forward,training_bins=bins[name,size,fold,seed],training_action_count_boundaries=countcuts[name,size,fold]))
     print('REPLAY',name,fold,size,seed,'passed',flush=True)
     write(ROOT/'STATUS.json',dict(stage='replay',completed=len(checkpoint_checks),total=90,sealed_access=False))
 table('replay.csv',gate)
 write(ROOT/'REPLAY_GATE.json',dict(passed=True,rows=len(gate),G1_noop_verified=True,executed_action_and_e_verified=True,no_op_a1_not_recorded=True,score_source='CPU reconstruction of original checkpoint; original scores not stored',cache_U_identity_tolerance=TOL,singleton_U_tolerance=p['batch_singleton_tolerance_m'],max_singleton_U_difference=max(r['U_difference'] for r in gate),checkpoints=checkpoint_checks,sealed_access=False))
 # No decomposition starts before every replay passes.
 metrics=['G1','U','Bm','gap','L_narrow','L_rank','L_miss','L_harm','random_Bm','narrow_excess','topm_positive_random','rank_excess','topm_random_D','all_random_D','always_execute','always_noop']
 rows=[];cal=[];recordrows=[];summaries=[];strata=[]
 for name in p['models']:
  for size in p['sizes']:
   for perc in [1,5,10]:
    rec=defaultdict(list);eligible=defaultdict(list);strat=defaultdict(list);m1=[]
    for q in p['queue']:
     sid=q['scene_id'];f=bygroup[q['group']];d=gains[name,sid];rs=[]
     for seed in p['seeds']:
      s=arrays[name,size,seed,sid];r=components(d,s,perc);rs.append(r)
      rows.append(dict(model=name,size=size,p=perc,seed=seed,scene_id=sid,group=q['group'],fold=f,**r))
      if perc==1 and len(d):
       b=int(np.searchsorted(bins[name,size,f,seed],float(s.max()),side='right'))
       cal.append(dict(model=name,size=size,seed=seed,scene_id=sid,group=q['group'],fold=f,bin=b,actual_bins=len(bins[name,size,f,seed])+1,score=float(s.max()),D=r['D1'],positive=float(r['D1']>0),negative=max(-r['D1'],0.)))
     vals={k:float(np.mean([r[k] for r in rs])) for k in metrics};rec[q['group']].append(vals)
     if len(d):
      eligible[q['group']].append(vals);b=int(np.searchsorted(countcuts[name,size,f],len(d),side='right'));strat[b,q['group']].append(vals);m1.append((q['group'],int(rs[0]['m']==1)))
    for population,rr in [('all',rec),('swap',eligible)]:
     means={g:{k:float(np.mean([v[k] for v in vs])) for k in metrics} for g,vs in rr.items()}
     for g,values in means.items():recordrows.append(dict(model=name,size=size,p=perc,population=population,group=g,windows=len(rr[g]),**values))
     for k in metrics:summaries.append(dict(model=name,size=size,p=perc,population=population,metric=k,**ci([v[k] for v in means.values()])))
     den=float(np.mean([v['gap'] for v in means.values()]))
     for k in ['L_narrow','L_rank','L_miss','L_harm']:
      summaries.append(dict(model=name,size=size,p=perc,population=population,metric=k+'_share',n=len(means),mean=float(np.mean([v[k] for v in means.values()]))/den if den else None,SD=None,lower=None,upper=None))
    for b in sorted({k[0] for k in strat}):
     means=[{k:float(np.mean([v[k] for v in vs])) for k in metrics} for (bb,g),vs in strat.items() if bb==b]
     for k in metrics:strata.append(dict(model=name,size=size,p=perc,stratum=b,metric=k,windows=sum(len(vs) for (bb,g),vs in strat.items() if bb==b),**ci([v[k] for v in means])))
    sums=defaultdict(list)
    for g,v in m1:sums[g].append(v)
    summaries.append(dict(model=name,size=size,p=perc,population='swap',metric='m1_window_fraction',n=len(m1),mean=float(np.mean([v for g,v in m1])),SD=None,lower=None,upper=None))
    summaries.append(dict(model=name,size=size,p=perc,population='swap',metric='m1_recording_equal_fraction',n=len(sums),mean=float(np.mean([np.mean(v) for v in sums.values()])),SD=None,lower=None,upper=None))
 table('window_seed_decomposition.csv',rows);table('recording_decomposition.csv',recordrows);table('summary.csv',summaries);table('action_count_strata.csv',strata);table('top1_calibration_rows.csv',cal)
 calibration=[]
 for name in p['models']:
  for size in p['sizes']:
   for b in range(5):
    rr=[r for r in cal if r['model']==name and r['size']==size and r['bin']==b];by=defaultdict(list)
    for r in rr:by[r['group']].append(r)
    # Each scene first averages available seed assignments within the given bin.
    for k in ['D','positive','negative']:
     vals=[]
     for g,vs in by.items():
      scenes=defaultdict(list)
      for r in vs:scenes[r['scene_id']].append(r[k])
      vals.append(float(np.mean([np.mean(v) for v in scenes.values()])))
     calibration.append(dict(model=name,size=size,bin=b,metric=k,windows=len({r['scene_id'] for r in rr}),scene_seed_rows=len(rr),**ci(vals)))
 table('top1_calibration.csv',calibration)
 # Supplementary existing learning-curve description (paired increments, no claims).
 concentration=[];foldseed=[];events={};steps=[]
 for name in p['models']:
  for size in p['sizes']:
   events[name,size]=set(r['group'] for r in gate if r['model']==name and r['size']==size and r['cache_U']<-.5)
  for small in [20,40]:
   seed_rec={}
   for seed in p['seeds']:
    gr=defaultdict(list)
    for q in p['queue']:
     sid=q['scene_id'];r64=next(r for r in evals[name,sid]['policies'] if r['size']==64 and r['seed']==seed);rs=next(r for r in evals[name,sid]['policies'] if r['size']==small and r['seed']==seed);gr[q['group']].append(r64['U']-rs['U'])
    seed_rec[seed]={g:float(np.mean(v)) for g,v in gr.items()}
    for f in range(5):foldseed.append(dict(model=name,comparison=f'64-{small}',seed=seed,fold=f,**ci([seed_rec[seed][g] for g in p['outer_splits'][str(f)]['test']])))
   delta={g:float(np.mean([seed_rec[s][g] for s in p['seeds']])) for g in groups};order=sorted(delta,key=lambda g:(-delta[g],g));net=sum(delta.values());positive=sum(max(v,0) for v in delta.values())
   for rank,g in enumerate(order):concentration.append(dict(model=name,comparison=f'64-{small}',rank=rank+1,group=g,delta_U=delta[g],share_net=delta[g]/net if net else None,share_positive=max(delta[g],0)/positive if positive else None))
   keep=order[5:];write(ROOT/f'{name}_64_minus_{small}_concentration.json',dict(all=ci(list(delta.values())),top5=order[:5],top5_net_share=sum(delta[g] for g in order[:5])/net if net else None,after_removing_top5=ci([delta[g] for g in keep]),after_removing_largest=ci([delta[g] for g in order[1:]]),per_seed={str(s):ci(list(v.values())) for s,v in seed_rec.items()}))
 for c in choices:steps.append(dict(model=c['model'],fold=c['fold'],size=c['size'],step=c['step']))
 table('paired_contributions.csv',concentration);table('paired_fold_seed.csv',foldseed);table('selected_steps.csv',steps)
 write(ROOT/'catastrophic_overlap.json',{name:{str(size):sorted(events[name,size]) for size in p['sizes']} for name in p['models']})
 write(ROOT/'RESULTS.json',dict(summary=summaries,calibration=calibration,step_choices=steps,interpretation='post-hoc diagnostic only',seed_averaged_before_recording=True,sealed_access=False))
 write(ROOT/'STATUS.json',dict(status='complete',replay_passed=True,rows=len(rows),seconds=time.time()-started,sealed_access=False,GPU_used=False,backbone_forward=False))
 report(summaries,calibration)

def report(summaries,calibration):
 def get(n,s,p,k,pop='all'):return next(r for r in summaries if (r['model'],r['size'],r['p'],r['metric'],r['population'])==(n,s,p,k,pop))
 lines=['# 固定预算 swap 收益兑现差距的事后分解','', '只读 CPU checkpoint 推理；不重训，不重新选择 step/阈值，封存数据未访问。原完整 score 未保存：本轮重建分数；执行动作/e复核通过，no-op的未执行a1身份原记录缺失，不能确认其身份完全一致。','', '以下单位 mm；全窗口、seed先平均、recording等权。区间为描述性95%t-CI，条件于已拟合模型，不含完整训练随机性。四项为相对事后oracle的差距，不是可消除错误或原因。','', '|模型|规模|p|G1|U|事后缩小|事后榜首|事后错失|事后承损|m=1占比（swap窗口）|','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
 for n in ['SF','WF']:
  for s in [20,40,64]:
   for p in [1,5,10]:
    values=[1000*get(n,s,p,k)['mean'] for k in ['G1','U','L_narrow','L_rank','L_miss','L_harm']]
    frac=get(n,s,p,'m1_window_fraction','swap')['mean'];lines.append('|'+f'{n}|{s}|{p}%|'+ '|'.join(f'{v:.3f}' for v in values)+f'|{frac:.1%}|')
 lines+=['','完整均值/CI、条件子集、动作数分层、解析机会基线、五箱校准分别见 tables/summary.csv、action_count_strata.csv、top1_calibration.csv。比例只报点估计；无swap四项为0。','', '## WF 配对增量集中度（仅敏感性分析）','']
 for small in [20,40]:
  r=read(ROOT/f'WF_64_minus_{small}_concentration.json');a=r['all'];b=r['after_removing_top5'];lines.append(f"- 64−{small}：原均值 {a['mean']*1000:.3f} mm；最大5个recording占净增量 {r['top5_net_share']:.1%}；移除后75个均值 {b['mean']*1000:.3f} mm，描述性CI [{b['lower']*1000:.3f}, {b['upper']*1000:.3f}] mm。净份额可超过100%（其余可能负贡献）。")
 lines+=['','## 解释边界','', '不以本轮诊断升级上一轮的跨backbone结论。高分集合含好动作但Top1不兑现、执行损失较大等现象只定位差距，不证明原因。score不解释为概率；分箱边界取自己的训练侧Top1分数，各fold/seed边界不共用。第3步场景分组未注册，本轮未做。','', '原结果U为独立singleton forward；分解U为同一完整gain矩阵中的D。二者差异按原forward容差单独核验，见 REPLAY_GATE.json。']
 (ROOT/'实验报告.md').write_text('\n'.join(lines),encoding='utf-8')

if __name__=='__main__':
 try:main()
 except Exception as e:
  write(ROOT/'STATUS.json',dict(status='failed',error=repr(e),sealed_access=False));raise
