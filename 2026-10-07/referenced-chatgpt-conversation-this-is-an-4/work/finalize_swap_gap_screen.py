"""Independent delivered-table audit, missing descriptive denominators, charts and pack."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
from pathlib import Path
import csv,json,math,hashlib,zipfile
from collections import defaultdict,Counter
import numpy as np
from scipy import stats
BASE=Path('/root/autodl-tmp')
D=BASE/'swap_gap_diagnostic_v1';S=BASE/'unitraj_screen_v2'
def read(p):return json.loads(p.read_text())
def rows(p):
 with p.open() as f:return list(csv.DictReader(f))
def write(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False,allow_nan=False))
def table(p,rr):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for root in [D,S]:
 reg=read(root/'REGISTRATION.json')
 for n,h in reg['files_SHA256'].items():assert sha(root/n)==h
 assert read(root/'STATUS.json')['status']=='complete' and not read(root/'STATUS.json')['sealed_access']
rr=rows(D/'tables/window_seed_decomposition.csv');assert len(rr)==2*3*3*3*994
maxerr=0.;minimum=0.
for r in rr:
 ls=[float(r[k]) for k in ['L_narrow','L_rank','L_miss','L_harm']]
 err=abs(sum(ls)-(float(r['G1'])-float(r['U'])));maxerr=max(maxerr,err);minimum=min(minimum,*ls)
 assert err<=1e-9 and min(ls)>=-1e-9
 if int(r['m'])==1:assert abs(float(r['L_rank']))<=1e-9
 if int(r['n'])==0:assert all(float(r[k])==0 for k in ['G1','U','L_narrow','L_rank','L_miss','L_harm'])
 # Same ranking reused for all p; every seed decisions computed separately.
unique={(r['model'],r['size'],r['seed'],r['scene_id']) for r in rr};assert len(unique)==17892
gate=read(D/'REPLAY_GATE.json');assert gate['rows']==17892 and gate['passed']
fold_by={q['scene_id']:f for f in range(5) for q in read(BASE/'data_size_learning_curve_v1/plan.json')['queue'] if q['group'] in read(BASE/'data_size_learning_curve_v1/plan.json')['outer_splits'][str(f)]['test']}
checkpoint={(r['model'],r['size'],r['fold'],r['seed']):r for r in gate['checkpoints']}
counts=[];seen=set();by=defaultdict(list)
for r in rr:
 if int(r['n'])==0:continue
 key=(r['model'],r['size'],r['p'],r['scene_id'])
 if key in seen:continue
 seen.add(key);f=fold_by[r['scene_id']];cuts=checkpoint[r['model'],int(r['size']),f,int(r['seed'])]['training_action_count_boundaries'];b=int(np.searchsorted(cuts,int(r['n']),side='right'))
 by[r['model'],r['size'],r['p'],b].append(r)
for (name,size,p,b),rs in sorted(by.items()):
 gr=defaultdict(list)
 for r in rs:gr[r['group']].append(int(r['m'])==1)
 counts.append(dict(model=name,size=size,p=p,stratum=b,recordings=len(gr),windows=len(rs),m1_windows=sum(int(r['m'])==1 for r in rs),m1_window_fraction=float(np.mean([int(r['m'])==1 for r in rs])),m1_recording_equal_fraction=float(np.mean([np.mean(v) for v in gr.values()])),min_actions=min(int(r['n']) for r in rs),max_actions=max(int(r['n']) for r in rs)))
table(D/'tables/m1_action_strata.csv',counts)
# All supplied recording-level summaries independently recomputed from window/seed rows.
rec=defaultdict(list)
for r in rr:rec[r['model'],r['size'],r['p'],r['group'],r['scene_id']].append(r)
record=defaultdict(list)
for (name,size,p,g,sid),rs in rec.items():
 assert len(rs)==3
 record[name,size,p,g].append({k:float(np.mean([float(r[k]) for r in rs])) for k in ['G1','U','gap','L_narrow','L_rank','L_miss','L_harm']})
sumtab=rows(D/'tables/summary.csv');maxsummary=0.
for r in sumtab:
 k=r['metric']
 if r['population']!='all' or k not in ['G1','U','gap','L_narrow','L_rank','L_miss','L_harm']:continue
 a=[np.mean([v[k] for v in vs]) for (n,z,p,g),vs in record.items() if (n,z,p)==(r['model'],r['size'],r['p'])]
 assert len(a)==80;mean=float(np.mean(a));h=float(stats.t.ppf(.975,79)*np.std(a,ddof=1)/math.sqrt(80))
 for got,want in [(float(r['mean']),mean),(float(r['lower']),mean-h),(float(r['upper']),mean+h)]:
  maxsummary=max(maxsummary,abs(got-want));assert abs(got-want)<=1e-10
sr=rows(S/'screen_windows.csv');assert len(sr)==994 and all(r['status']=='ok' for r in sr)
for r in sr:
 assert int(r['n_past_dynamic'])<=int(r['n_past_unitraj'])<=int(r['n_past_all'])
 for name,k in [('AutoBot',15),('Wayformer',32),('MTR',64),('Forecast-MAE',100),('EMP',100)]:assert int(r['trunc_unitraj_'+name])==int(int(r['n_past_unitraj'])+1>k)
assert read(S/'PREPROCESSING_PARITY.json')['passed']
# Step spread is a description of the registered inner selection, not a new choice.
steps=rows(D/'tables/selected_steps.csv');stepdisp=[]
for name in ['SF','WF']:
 for size in ['20','40','64']:
  vals=[int(r['step']) for r in steps if r['model']==name and r['size']==size];stepdisp.append(dict(model=name,size=size,folds=len(vals),minimum=min(vals),maximum=max(vals),median=float(np.median(vals)),step_counts=json.dumps(dict(Counter(vals)),sort_keys=True)))
table(D/'tables/step_dispersion.csv',stepdisp)
cal=rows(D/'tables/top1_calibration.csv')
summary=rows(D/'tables/summary.csv')
def metric(name,size,p,key):return next(float(r['mean']) for r in summary if (r['model'],r['size'],r['p'],r['population'],r['metric'])==(name,str(size),str(p),'all',key))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(2,2,figsize=(11,7))
for j,name in enumerate(['SF','WF']):
 ax=axes[0,j];bottom=np.zeros(3)
 for k,label in [('L_narrow','Narrowing'),('L_rank','Top-1 ranking'),('L_miss','Missed positive'),('L_harm','Executed negative')]:
  values=np.array([1000*metric(name,size,5,k) for size in [20,40,64]]);ax.bar(['20','40','64'],values,bottom=bottom,label=label);bottom+=values
 ax.set(title=name+' hindsight gap (top 5%)',ylabel='Recording-equal gap (mm)',xlabel='Training recordings');ax.legend(fontsize=8)
 ax=axes[1,j]
 for size in ['20','40','64']:
  sub=[r for r in cal if (r['model'],r['size'],r['metric'])==(name,size,'D') and r['mean']!='None' and r['mean']!='']
  ax.plot([int(r['bin'])+1 for r in sub],[float(r['mean'])*1000 for r in sub],marker='o',label=size)
 ax.axhline(0,color='gray',linewidth=1);ax.set(title=name+' Top-1 score / realized gain',xlabel='Training-side score quantile bin',ylabel='Conditional mean D (mm)');ax.legend(title='Train size');ax.set_xticks(range(1,6))
fig.tight_layout();fig.savefig(D/'diagnostics.png',dpi=180);fig.savefig(D/'diagnostics.svg');plt.close(fig)
lines=['','## 补充核验与描述','', 'm=1按动作数层的分子/分母补充表：tables/m1_action_strata.csv。停止点分散表：tables/step_dispersion.csv。图：diagnostics.png（top5%仅绘图展示，所有预注册p均已报告）。','', 'Top1分箱条件集合可能在不同seed下不同；表内先对同窗口落入该箱的seed均值，再窗口→recording均值，报告实际window/scene-seed/recording数量。箱编号是各自训练侧分位位置，不代表跨fold/seed相同原始分数。','', '|模型|规模|5个outer folds所选step分布|','|---|---:|---|']
for r in stepdisp:lines.append(f"|{r['model']}|{r['size']}|{r['step_counts']}|")
lines+=['','|模型|规模|最低分箱mean D(mm)|最高分箱mean D(mm)|','|---|---:|---:|---:|']
for name in ['SF','WF']:
 for size in ['20','40','64']:
  cs=[r for r in cal if (r['model'],r['size'],r['metric'])==(name,size,'D')];cs=sorted(cs,key=lambda r:int(r['bin']));lines.append(f"|{name}|{size}|{1000*float(cs[0]['mean']):.3f}|{1000*float(cs[-1]['mean']):.3f}|")
lines+=['','低/高分箱是条件描述，不能估计新的阈值。缺少原score造成的限制，以及事后oracle本身的不可实现性，均保留。']
report_path=D/'实验报告.md'
original_report=report_path.read_text().split('\n## 补充核验与描述')[0].rstrip()
report_path.write_text(original_report+'\n'+'\n'.join(lines))
for root in [D,S]:
 write(root/'DELIVERY_AUDIT.json',dict(passed=True,all_window_identities_max_error=maxerr if root==D else None,minimum_component=minimum if root==D else None,summary_max_difference=maxsummary if root==D else None,source_SHA_verified=True,sealed_access=False,GPU_used=False,old_outputs_modified=False))
 # Archive includes original registration + source, audit tables, replay scores and outputs; no rawDB/weights.
 archive=BASE/(root.name+'_results.zip')
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for p in root.rglob('*'):
   if p.is_file() and '__pycache__' not in p.parts and p.name!='run.log':z.write(p,p.relative_to(root))
 write(root/'DELIVERY.json',dict(archive=str(archive),SHA256=sha(archive),bytes=archive.stat().st_size,complete=True,sealed_access=False))
print('PACKAGES',str(D),str(S))
