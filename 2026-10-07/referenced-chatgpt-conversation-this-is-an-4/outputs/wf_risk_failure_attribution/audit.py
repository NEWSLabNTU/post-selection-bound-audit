"""Frozen cached failure attribution. No backbone forward or model refit."""
from pathlib import Path
import os,sys,json,hashlib,copy,csv,itertools,time,argparse
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
ROOT=Path(__file__).resolve().parent
SC=ROOT.parent/'selector_selection_conditioned_v1'
if not SC.exists():SC=ROOT.parent/'selection_conditioned'
sys.path.insert(0,str(SC))
import core as c
from weights import distribution
import numpy as np,torch
import torch.nn.functional as F
from scipy.spatial.distance import cdist
from scipy.special import expit
from functools import lru_cache
torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
RES=ROOT/'results';RES.mkdir(exist_ok=True)
PLAN=json.loads((ROOT/'plan.json').read_text())
ARMS=PLAN['arms'];STEPS=PLAN['checkpoints'];SEEDS=PLAN['seeds']
PAIRS=list(itertools.combinations(range(4),2))
SOURCES={}

def read(p):return json.loads(Path(p).read_text())
def write(p,x):c.write(p,x)
def recorded(p):
 p=Path(p);h=c.sha(p)
 if str(p) in SOURCES:assert SOURCES[str(p)]==h
 SOURCES[str(p)]=h
 return p
@lru_cache(1024)
def gains(s):
 p=recorded(c.INPUT/'gains/WF'/(s+'.npz'));z=c.npz(p)
 assert c.sha(p) in read(p.with_suffix('.json'))['files'].values()
 return z['D'].ravel()
@lru_cache(1024)
def scores(p):return c.npz(recorded(p))['scores']
@lru_cache(512)
def metap(p):return read(recorded(Path(p)/'complete.json'))
def src(a,stage,f,seed,pair=None):return c.risksource(a,stage,'WF',f,seed,pair=pair)
def deep(a,f,p,seed):return src(a,'deep',f,seed,pair=p)
def features(stage,f,p=None):return c.PREV/'results/deep_features/WF'/str(f)/p if stage=='deep' else c.INPUT/'outer_features/WF'/str(f)
def feature(prefix,part,s):return c.npz(recorded(prefix/part/(s+'.npz')))['X']
def model(p):
 z=torch.load(recorded(p),weights_only=True,map_location='cpu');m=c.ranker();m.load_state_dict(z['state_dict']);m.eval()
 return m,z
def flatstate(z):return torch.cat([x.flatten() for x in z['state_dict'].values()])
def pct(x,q):return float((np.sum(x<q)+.5*np.sum(x==q))/len(x)*100) if len(x) else None
def riskrank(v,q):return pct(v,q) # 100 = highest predicted risk
def csvout(name,rows):
 if not rows:return
 keys=list(dict.fromkeys(k for r in rows for k in r));p=RES/(name+'.csv')
 with p.open('w',newline='',encoding='utf-8-sig') as h:
  w=csv.DictWriter(h,fieldnames=keys);w.writeheader()
  for r in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()})
def proofs(stage,f,p,seed):
 path=src('R1',stage,f,seed,pair=p);meta=metap(str(path));proof=read(recorded(path/'weight_provenance.json'))
 assert set(x['scene_id'] for x in proof)==set(meta['train_ids'])
 for r in proof:
  assert r['scene_id'] not in r['policy_train_ids'] and r['scene_id'] not in r['policy_checkpoint_selection_ids']
  assert set(r['policy_train_ids'])<=set(meta['train_ids']) and set(r['policy_checkpoint_selection_ids'])<=set(meta['train_ids'])
  assert c.sha(r['policy_source'])==r['policy_source_sha256']
 return meta,{r['scene_id']:r for r in proof}
def top_from_proof(r):
 b=scores(r['policy_source']);return int(b.argmax()) if len(b) and b.max()>0 else None
def normgrad(m):return torch.cat([x.grad.flatten() for x in m.parameters()])
def gradstats(a,b):
 an=float(a.norm());bn=float(b.norm());return dict(first_norm=an,second_norm=bn,difference_norm=float((a-b).norm()),cosine=float(torch.dot(a,b)/(a.norm()*b.norm())) if an and bn else None,bitwise_identical=torch.equal(a,b))

def registration():
 names=['PROTOCOL.md','plan.json','audit.py'];files={n:c.sha(ROOT/n) for n in names}
 q=ROOT/'REGISTRATION.json'
 if q.exists():assert read(q)['files']==files
 else:write(q,dict(files=files,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),before_audits=True,previous_contract=c.contract()))
 assert c.contract()==read(SC/'REGISTRATION_MANIFEST.json')['contract']
 assert read(SC/'results/final_audit.json')['passed']
 assert read(c.PREV/'results/final_audit.json')['passed']
 reservation=read(recorded(SC/'development/confirmation_reservation.json'))
 assert reservation['labels_read'] is False and reservation['model_inference'] is False
 entries=c.PANEL['entries'];assert len({e['group'] for e in entries})==len(entries)==100
 print('REGISTRATION_VALID',flush=True)

def A():
 comparisons=[];traces=[]
 for f in range(5):
  for k,l in PAIRS:
   p=f'{k}_{l}'
   for seed in SEEDS:
    p0=deep('R0',f,p,seed);ps=deep('R-sham',f,p,seed);m0=metap(str(p0));ms=metap(str(ps))
    assert m0['train_ids']==ms['train_ids'] and m0['validation_ids']==ms['validation_ids'] and m0['positive_weight']==ms['positive_weight']
    for step in STEPS:
     z0=torch.load(recorded(p0/str(step)/'model.pt'),weights_only=True,map_location='cpu');zs=torch.load(recorded(ps/str(step)/'model.pt'),weights_only=True,map_location='cpu')
     t0=flatstate(z0);ts=flatstate(zs);maxd=0.;same=True
     for part,ids in [('train',m0['train_ids']),('val',m0['validation_ids'])]:
      for sid in ids:
       x=scores(str(p0/str(step)/part/(sid+'.npz')));y=scores(str(ps/str(step)/part/(sid+'.npz')))
       assert x.shape==y.shape;same &= np.array_equal(x,y)
       if len(x):maxd=max(maxd,float(np.max(np.abs(x-y))))
     comparisons.append(dict(fold=f,pair=p,seed=seed,step=step,constant=m0['constant_fallback'],parameters_bitwise_equal=torch.equal(t0,ts),parameter_L2=float((t0-ts).norm()),logits_bitwise_equal=same,max_logit_difference=maxd))
  print('A_MATCHED_FOLD',f,flush=True)
 # Controlled gradients use original outer training batch; no outer-test labels.
 gradients=[]
 for f in range(5):
  for seed in SEEDS:
   meta,proof=proofs('outer',f,None,seed);ids=meta['train_ids'];prefix=features('outer',f)
   tb=c.SceneBatch([(s,prefix/'train'/(s+'.npz')) for s in ids],'WF','cpu',ids,c.OLD)
   q0=np.zeros(tuple(tb.mask.shape),np.float32);qs=q0.copy();maximum=(-1,None)
   for j,(sid,n) in enumerate(zip(ids,tb.lengths)):
    b=scores(proof[sid]['policy_source']);u,_=distribution(n,'R0',b,'WF',f,ids,sid,seed);v,chosen=distribution(n,'R-sham',b,'WF',f,ids,sid,seed)
    q0[j,:n]=u;qs[j,:n]=v
    if n:
     ix=int(np.argmax(np.abs(u-v)));key=float(abs(u[ix]-v[ix]))
     if key>maximum[0]:maximum=(key,(j,sid,ix,n,float(u[ix]),float(v[ix])))
   initial,_,_=c.initialize(seed,f,'cpu',c.OLD)
   initcopy,_,_=c.initialize(seed,f,'cpu',c.OLD);assert all(torch.equal(a,b) for a,b in zip(initial.parameters(),initcopy.parameters()))
   models=[];grads=[];losses=[];clipped=[]
   for q in [q0,qs]:
    m,opt,_=c.initialize(seed,f,'cpu',c.OLD);logit=tb.scores(m)
    loss=(F.binary_cross_entropy_with_logits(logit,(tb.g<-.5).float(),pos_weight=torch.tensor(meta['positive_weight']),reduction='none')*torch.from_numpy(q)).sum(1).mean()
    loss.backward();grads.append(normgrad(m).clone());losses.append(float(loss.detach()))
    torch.nn.utils.clip_grad_norm_(m.parameters(),c.OLD['clip']);clipped.append(normgrad(m).clone());opt.step();models.append(m)
   original=c.old.loss(initial,tb,'risk',meta['positive_weight']);assert abs(float(original.detach())-losses[0])<2e-6
   gradients.append(dict(fold=f,seed=seed,train_scenes=len(ids),loss_R0=losses[0],loss_Rsham=losses[1],original_R0_loss=float(original.detach()),unclipped=gradstats(*grads),clipped=gradstats(*clipped),one_AdamW_update_parameter_difference=float(torch.cat([(a-b).flatten() for a,b in zip(models[0].parameters(),models[1].parameters())]).norm()),weight_sums_equal=True,zero_test_label_access=True))
   _,(j,sid,ix,n,w0,ws)=maximum;initial.zero_grad();v=initial(torch.from_numpy(feature(prefix,'train',sid)))[ix];y=float(gains(sid)[ix]<-.5)
   bce=F.binary_cross_entropy_with_logits(v,torch.tensor(y),pos_weight=torch.tensor(meta['positive_weight']));bce.backward();basegrad=normgrad(initial)
   tr=dict(fold=f,seed=seed,scene_id=sid,action_index=ix,selection_reason='maximum_abs_weight_difference_no_D_selection',D=float(gains(sid)[ix]),R0_weight=w0,Rsham_weight=ws,BCE=float(bce.detach()),R0_scene_equal_loss_contribution=float(bce.detach())*w0/len(ids),Rsham_scene_equal_loss_contribution=float(bce.detach())*ws/len(ids),contribution_gradient=gradstats(basegrad*w0/len(ids),basegrad*ws/len(ids)),initial_logit=float(v.detach()),model_initialization_identical=True)
   oldch=read(SC/'results/checkpoint_choices.json');th=read(SC/'results/thresholds.json')
   tr['locked_outer']=[]
   for arm in ['R0','R-sham']:
    step=oldch['outer_steps'][arm]['WF'][str(f)];risk=scores(str(src(arm,'outer',f,seed)/str(step)/'train'/(sid+'.npz')))[ix]
    rule=next(r['risk_rule'] for r in th['primary'] if (r['model'],r['arm'],r['fold'])==('WF',arm,f))
    tr['locked_outer'].append(dict(arm=arm,step=step,risk_logit=float(risk),threshold_rule=rule,action_vetoed=not c.oldcal.accepted(float(expit(risk)),rule,'risk'),training_action_not_an_outer_test_decision=True))
   # Trace this same action on every matched deep domain where it was in training.
   tr['matched_step_logits']=[]
   for k,l in PAIRS:
    p=f'{k}_{l}';r=deep('R0',f,p,seed)
    if sid not in metap(str(r))['train_ids']:continue
    for step in STEPS:tr['matched_step_logits'].append(dict(pair=p,step=step,R0=float(scores(str(r/str(step)/'train'/(sid+'.npz')))[ix]),Rsham=float(scores(str(deep('R-sham',f,p,seed)/str(step)/'train'/(sid+'.npz')))[ix])))
   traces.append(tr)
  print('A_GRADIENT_FOLD',f,flush=True)
 rows=list(csv.DictReader((SC/'results/tables/decisions.csv').open()));a={(r['fold'],r['seed'],r['scene_id']):r for r in rows if r['model']=='WF' and r['arm']=='R0'};b={(r['fold'],r['seed'],r['scene_id']):r for r in rows if r['model']=='WF' and r['arm']=='R-sham'}
 assert a.keys()==b.keys();decisions_equal=all((a[k]['executed'],a[k]['U'])==(b[k]['executed'],b[k]['U']) for k in a)
 write(RES/'A.json',dict(matched= comparisons,controlled_gradients=gradients,traces=traces,WF_final_decisions_equal=decisions_equal,all_parameters_equal=all(r['parameters_bitwise_equal'] for r in comparisons),all_logits_equal=all(r['logits_bitwise_equal'] for r in comparisons),different_gradients=sum(not r['unclipped']['bitwise_identical'] for r in gradients),no_refits=True))
 csvout('A_matched',comparisons);write(RES/'A.complete.json',dict(passed=True,count=len(comparisons)))

def B():
 events=[];curves=[];losslookup={};valU={}
 for f in range(5):
  for k,l in PAIRS:
   p=f'{k}_{l}'
   for seed in SEEDS:
    meta,proof=proofs('deep',f,p,seed);train=meta['train_ids'];val=meta['validation_ids'];traincats={}
    for sid in train:
     ix=top_from_proof(proof[sid])
     if ix is not None and gains(sid)[ix]<-.5:traincats[sid]=ix
    bbase=c.PREV/'results/deep/B/WF'/str(f)/p/str(seed)
    bm=metap(str(bbase));assert bm['train_ids']==train and not set(train)&set(val)
    vb={s:scores(str(bbase/'100/val'/(s+'.npz'))) for s in val}
    for arm in ARMS:
     source=deep(arm,f,p,seed);sm=metap(str(source));assert sm['train_ids']==train and sm['positive_weight']==meta['positive_weight']
     metrics=read(recorded(source/'metrics.json'))
     for r in metrics:
      if r['part']=='val':losslookup[(arm,f,p,seed,r['step'],r['scene_id'])]=r['risk_loss']
     for step in STEPS:
      top=[]
      for sid in train:
       ix=top_from_proof(proof[sid]);v=scores(str(source/str(step)/'train'/(sid+'.npz')))
       if ix is not None:top.append((sid,ix,float(gains(sid)[ix]),float(v[ix])))
      safe=np.array([v for s,i,d,v in top if d>=-.5]);allv=np.array([v for s,i,d,v in top])
      for sid,ix in traincats.items():
       score=scores(str(source/str(step)/'train'/(sid+'.npz')));v=float(score[ix]);w=meta['positive_weight'];loss=float(np.logaddexp(0,-v)*w)
       events.append(dict(arm=arm,fold=f,pair=p,seed=seed,step=step,scene_id=sid,action_index=ix,D=float(gains(sid)[ix]),weighted_positive_BCE=loss,unweighted_positive_BCE=float(np.logaddexp(0,-v)),risk_logit=v,recall_logit0=v>0,risk_rank_percentile_in_train_BTop1=riskrank(allv,v),margin_vs_safe_median=v-float(np.median(safe)) if len(safe) else None,margin_vs_safe_max=v-float(safe.max()) if len(safe) else None,train_only=True,query_policy_train_size=len(proof[sid]['policy_train_ids'])))
      for sid in val:
       b=vb[sid];ix=int(b.argmax()) if len(b) and b.max()>0 else None;v=scores(str(source/str(step)/'val'/(sid+'.npz')))
       u=float(gains(sid)[ix]) if ix is not None and v[ix]<=0 else 0.
       valU[(arm,f,p,seed,step,sid)]=u
      selected=[r for r in events if (r['arm'],r['fold'],r['pair'],r['seed'],r['step'])==(arm,f,p,seed,step)]
      curves.append(dict(arm=arm,fold=f,pair=p,seed=seed,step=step,train_selected_cat_scenes=len(selected),train_positive_BCE=float(np.mean([r['weighted_positive_BCE'] for r in selected])) if selected else None,train_recall_logit0=float(np.mean([r['recall_logit0'] for r in selected])) if selected else None,val_weighted_BCE=float(np.mean([losslookup[(arm,f,p,seed,step,s)] for s in val])),val_diagnostic_U=float(np.mean([valU[(arm,f,p,seed,step,s)] for s in val])),val_U_used_to_choose_step=False))
  print('B_CACHED_FOLD',f,flush=True)
 choices=read(SC/'results/checkpoint_choices.json');nested=[]
 for arm in ARMS:
  for f in range(5):
   for k in range(4):
    rows=[]
    for step in STEPS:
     vals=[];us=[];sub=[]
     for l in range(4):
      if l==k:continue
      pair='_'.join(map(str,sorted([k,l])))
      for seed in SEEDS:
       for s in c.groups(f)[l]:vals.append(losslookup[(arm,f,pair,seed,step,s)]);us.append(valU[(arm,f,pair,seed,step,s)])
       sub.extend(r for r in events if (r['arm'],r['fold'],r['pair'],r['seed'],r['step'])==(arm,f,pair,seed,step))
     assert len(vals)==180
     rows.append(dict(step=step,original_risk_inner_BCE=float(np.mean(vals)),diagnostic_inner_U=float(np.mean(us)),train_cat_BCE=float(np.mean([r['weighted_positive_BCE'] for r in sub])) if sub else None,train_cat_recall=float(np.mean([r['recall_logit0'] for r in sub])) if sub else None,independent_train_cat_scenes=len({r['scene_id'] for r in sub})))
    original=next(x['step'] for x in choices['choices'] if (x['arm'],x['model'],x['fold'],x['calibration_group'])==(arm,'WF',f,k));computed=min(rows,key=lambda r:(r['original_risk_inner_BCE'],r['step']))['step'];assert original==computed
    selected=next(r for r in rows if r['step']==original);last=rows[-1]
    nested.append(dict(arm=arm,fold=f,calibration_group=k,locked_step=original,curve=rows,original_step_reproduced=True,cat_fit_continues_after_stop=original<1000 and selected['train_cat_BCE'] is not None and last['train_cat_BCE']<selected['train_cat_BCE'],no_U_checkpoint_selection=True))
 write(RES/'B.json',dict(per_event=events,per_fit_curve=curves,nested=nested,risk_stop_was_BCE_not_U=True,train_scoring_cutoff_is_diagnostic=True,no_new_training=True,no_outer_test_used=True))
 csvout('B_events',events);csvout('B_curves',curves);write(RES/'B.complete.json',dict(passed=True,nested_steps_replayed=len(nested),events=len(events)))

def representations(m,z,x):
 with torch.inference_mode():
  t=torch.from_numpy(x.astype(np.float32));ln=m.net[0](t);h=m.net[1:5](ln);out=m.net[5](h).squeeze(-1)
  if z['constant_logit'] is not None:out=torch.full_like(out,z['constant_logit'])
 return [x.astype(np.float64),ln.numpy().astype(np.float64),h.numpy().astype(np.float64),out.numpy().reshape(-1,1).astype(np.float64)]

def C():
 # Explicit recording map proves group exclusion in all references.
 records={e['scene_id']:e['group'] for e in c.PANEL['entries']};records.update({e['scene_id']:e['group'] for e in read(SC/'development/SF_extraction.json')['entries']})
 contexts=[]
 for f in range(5):
  for k,l in PAIRS:
   p=f'{k}_{l}'
   for seed in SEEDS:
    meta,proof=proofs('deep',f,p,seed);queries=[];bp=c.PREV/'results/deep/B/WF'/str(f)/p/str(seed)
    for part,ids in [('train',meta['train_ids']),('val',meta['validation_ids'])]:
     for sid in ids:
      if part=='train':ix=top_from_proof(proof[sid]);size=len(proof[sid]['policy_train_ids'])
      else:
       b=scores(str(bp/'100/val'/(sid+'.npz')));ix=int(b.argmax()) if len(b) and b.max()>0 else None;size=len(meta['train_ids'])
      if ix is not None and gains(sid)[ix]<-.5:queries.append(dict(scene_id=sid,index=ix,part=part,D=float(gains(sid)[ix]),policy_train_size=size,kind='deep_train' if part=='train' else 'deep_heldout'))
    if queries:contexts.append(dict(stage='deep',fold=f,pair=p,seed=seed,meta=meta,proof=proof,queries=queries,steps=STEPS))
 outer=list(csv.DictReader((SC/'results/tables/risk_OOF_Top1.csv').open()));dev=read(SC/'development/WF_screening.json')['rows'];choices=read(SC/'results/checkpoint_choices.json')
 for f in range(5):
  for seed in SEEDS:
   meta,proof=proofs('outer',f,None,seed);queries=[]
   for r in outer:
    if r['model']=='WF' and r['arm']=='R0' and int(r['fold'])==f and int(r['seed'])==seed and float(r['B_U'])<-.5:
     queries.append(dict(scene_id=r['scene_id'],index=int(r['action_index']),part='test',D=float(r['B_U']),policy_train_size=80,kind='outer_test_known_case'))
   for r in dev:
    if r['fold']==f and r['seed']==seed and r['B_executed'] and r['D']<-.5:queries.append(dict(scene_id=r['scene_id'],index=r['Top1_index'],part='development',D=r['D'],policy_train_size=80,kind='previous_development_case'))
   if queries:contexts.append(dict(stage='outer',fold=f,pair=None,seed=seed,meta=meta,proof=proof,queries=queries,steps=None))
 write(RES/'C_query_registration.json',dict(contexts=[{k:v for k,v in x.items() if k not in ['meta','proof']} for x in contexts],known_label_cases_only=True,queries_not_used_for_any_choices=True,new_confirmation_access=False))
 rows=[];casecounts=[]
 for pos,ctx in enumerate(contexts):
  stage=ctx['stage'];f=ctx['fold'];p=ctx['pair'];seed=ctx['seed'];ids=ctx['meta']['train_ids'];prefix=features(stage,f,p);proof=ctx['proof'];trainx={s:feature(prefix,'train',s) for s in ids};top={s:top_from_proof(proof[s]) for s in ids}
  # One precommitted SHA-ordered safe Top1 per independent scene (there is one frozen policy per context).
  excluded_records={records[q['scene_id']] for q in ctx['queries']}
  reference_ids=[s for s in ids if records[s] not in excluded_records]
  anchors=[(s,i) for s,i in top.items() if s in reference_ids and i is not None and gains(s)[i]>=-.5]
  for arm in ARMS:
   source=src(arm,stage,f,seed,pair=p);sm=metap(str(source));assert sm['train_ids']==ids
   steps=STEPS if stage=='deep' else [choices['outer_steps'][arm]['WF'][str(f)]]
   for step in steps:
    outfile=RES/'C_cases'/f'{stage}_{arm}_{f}_{p}_{seed}_{step}.json'
    if outfile.exists():rows.extend(read(outfile));continue
    m,z=model(source/str(step)/'model.pt');xx=np.concatenate([trainx[s] for s in ids]);space=representations(m,z,xx);offset=np.r_[0,np.cumsum([len(trainx[s]) for s in ids])];refs={s:[a[offset[j]:offset[j+1]] for a in space] for j,s in enumerate(ids)}
    queryx=[]
    for q in ctx['queries']:
     sid=q['scene_id']
     x=c.npz(recorded(SC/'development/features/WF'/str(f)/(sid+'.npz')))['X'] if q['part']=='development' else feature(prefix,q['part'],sid)
     queryx.append(x[q['index']]);assert q['part']=='train' or sid not in ids
    qr=representations(m,z,np.stack(queryx));result=[]
    for layer,label in enumerate(['pre_LN184','learned_LN184','hidden32_SiLU','risk_logit']):
     anchorv=np.stack([refs[s][layer][i] for s,i in anchors]) if anchors else np.empty((0,space[layer].shape[1]));queries=np.concatenate([qr[layer],anchorv]);numq=len(ctx['queries']);nearest={};jindices={};safemin={};catmin={};identical_counts={}
     for library in ['all_legal_actions','crossfit_BTop1']:
      for s in reference_ids:
       action=np.arange(len(refs[s][layer])) if library=='all_legal_actions' else np.array([] if top[s] is None else [top[s]],dtype=int)
       if not len(action):continue
       # Deduplicate exact full184D rows, independent of layer/label, keep stable first index.
       _,first=np.unique(trainx[s][action],axis=0,return_index=True);action=action[np.sort(first)]
       dist=cdist(queries,refs[s][layer][action],metric='euclidean')
       # Exclude exact input duplicates of each query even if from another recording.
       rawq=np.concatenate([np.stack(queryx),np.stack([trainx[a][i] for a,i in anchors])]) if anchors else np.stack(queryx)
       for qi in range(len(queries)):
        dup=np.all(trainx[s][action]==rawq[qi],axis=1);dist[qi,dup]=np.inf
       best=dist.argmin(1);nearest[(library,s)]=dist[np.arange(len(queries)),best];jindices[(library,s)]=action[best]
       y=gains(s)[action]<-.5
       safemin[(library,s)]=dist[:,~y].min(1) if (~y).any() else np.full(len(queries),np.inf)
       catmin[(library,s)]=dist[:,y].min(1) if y.any() else np.full(len(queries),np.inf)
      sref=[s for s in ids if (library,s) in nearest]
      baseline=[];baseline_refs=[]
      for ai,(s,i) in enumerate(anchors):
       eligible=[t for t in sref if records[t]!=records[s]];d=np.array([nearest[(library,t)][numq+ai] for t in eligible]);d=np.sort(d[np.isfinite(d)])
       if len(d)>=PLAN['k']:baseline.append(float(d[PLAN['k']-1]));baseline_refs.append(dict(scene_id=s,kth_distance=float(d[PLAN['k']-1]),reference_scenes=len(d)))
      for qi,q in enumerate(ctx['queries']):
       sid=q['scene_id'];eligible=[s for s in sref if records[s]!=records[sid]]
       # Safe anchors have one fewer reference scene because their own scene is excluded.
       # Outcome-independent hash ordering removes one query reference scene to match that size.
       if anchors and len(eligible)>0:
        drop=min(eligible,key=lambda s:hashlib.sha256(('distance_reference_size_v1|'+s).encode()).digest());eligible=[s for s in eligible if s!=drop]
       ds=np.array([nearest[(library,s)][qi] for s in eligible]);order=np.argsort(ds,kind='stable');order=[int(j) for j in order if np.isfinite(ds[j])][:PLAN['k']]
       nn=[dict(scene_id=eligible[j],recording=records[eligible[j]],action_index=int(jindices[(library,eligible[j])][qi]),D=float(gains(eligible[j])[jindices[(library,eligible[j])][qi]]),distance=float(ds[j])) for j in order]
       if len(nn)<PLAN['k']:kth=None
       else:kth=nn[-1]['distance']
       rv=[];rw=[]
       for s in eligible:
        inds=np.arange(len(refs[s][3])) if library=='all_legal_actions' else np.array([top[s]],dtype=int)
        if len(inds):rv.extend(refs[s][3][inds,0]);rw.extend(np.full(len(inds),1/len(inds)))
       rv=np.asarray(rv);rw=np.asarray(rw);score=float(qr[3][qi,0]);rank=float((rw[rv<score].sum()+.5*rw[rv==score].sum())/rw.sum()*100) if len(rv) else None
       rec=dict(stage=stage,arm=arm,fold=f,pair=p,seed=seed,step=step,scene_id=sid,recording=records[sid],query_action_index=q['index'],query_D=q['D'],query_kind=q['kind'],risk_training_saw_query=sid in ids,policy_train_size=q['policy_train_size'],layer=label,library=library,reference_scenes=len(eligible),k=PLAN['k'],kth_distance=kth,distance_percentile_vs_safe_Top1=pct(np.array(baseline),kth) if kth is not None else None,mean_neighbor_distance=float(np.mean([r['distance'] for r in nn])) if nn else None,neighbors=nn,neighbor_D_median=float(np.median([r['D'] for r in nn])) if nn else None,neighbor_cat_fraction=float(np.mean([r['D']<-.5 for r in nn])) if nn else None,neighbor_beneficial_fraction=float(np.mean([r['D']>0 for r in nn])) if nn else None,nearest_safe_distance=min([float(safemin[(library,s)][qi]) for s in eligible],default=np.inf),nearest_cat_distance=min([float(catmin[(library,s)][qi]) for s in eligible],default=np.inf),risk_logit=score,scene_equal_risk_rank_percentile=rank,safe_distance_anchors=baseline_refs,checkpoint_constant_fallback=z['constant_logit'] is not None,input_normalization='original_frozen_feature_preprocessing_plus_learned_LN_no_new_scaler',training_reference_ids=eligible,query_excluded_from_references=True,confirmation_used=False)
       for key in ['nearest_safe_distance','nearest_cat_distance']:
        if not np.isfinite(rec[key]):rec[key]=None
       result.append(rec)
    write(outfile,result);rows.extend(result)
   print('C_CONTEXT',pos+1,len(contexts),stage,f,p,seed,arm,len(ctx['queries']),flush=True)
 write(RES/'C.json',dict(cases=rows,known_case_only=True,no_general_population_conclusion=True,independent_query_scenes=sorted({r['scene_id'] for r in rows}),independent_query_recordings=sorted({r['recording'] for r in rows}),contexts=len(contexts),outer_continuous_checkpoints_not_available=True,no_refits=True))
 csvout('C_cases',[{k:v for k,v in r.items() if k not in ['safe_distance_anchors','training_reference_ids']} for r in rows]);write(RES/'C.complete.json',dict(passed=True,case_rows=len(rows),contexts=len(contexts)))

def E():
 rows=list(csv.DictReader((SC/'results/tables/decisions.csv').open()));out=[]
 for arm in ['B']+ARMS:
  rr=[r for r in rows if r['model']=='WF' and r['arm']==arm];assert len(rr)==300
  by={};cat=set();events=0;executed=0;relative=[]
  for r in rr:
   s=r['scene_id'];u=float(r['U']);by.setdefault(s,[]).append(u);events+=u<-.5;executed+=r['executed']=='True'
   if u<-.5:cat.add(s)
   j=float(r['J0']);relative.append(u/j if j>0 else None)
  u=np.sort([np.mean(v) for v in by.values()]);trim=int(np.floor(.1*len(u)))
  out.append(dict(arm=arm,mean_U=float(u.mean()),bilateral10pct_trimmed_mean_U=float(u[trim:len(u)-trim].mean()),worst5_U=float(u[:5].mean()),worst10_U=float(u[:10].mean()),cat_per_all_scene_policy_observations=events/len(rr),cat_per_executed=events/executed if executed else None,unique_cat_scene_rate=len(cat)/len(by),cat_scenes=sorted(cat),mean_D_over_J0=float(np.mean([x for x in relative if x is not None])),D_over_J0_excluded_nonpositive_J0=sum(x is None for x in relative),rate_scope='original100_exploratory_panel_no_development_enrichment'))
 write(RES/'E.json',dict(metrics=out,decisions_changed=False,new_confirmation_used=False));csvout('E_metrics',out)

def finish():
 for n in ['A','B','C']:assert read(RES/(n+'.complete.json'))['passed']
 A=read(RES/'A.json');B=read(RES/'B.json');C0=read(RES/'C.json');E0=read(RES/'E.json')
 cases=C0['cases']
 assert all(r['scene_id'] not in r['training_reference_ids'] for r in cases)
 assert all(r['k']==10 and len({n['scene_id'] for n in r['neighbors']})==len(r['neighbors']) for r in cases)
 assert all(r['recording'] not in {n['recording'] for n in r['neighbors']} for r in cases)
 assert all(r['confirmation_used'] is False for r in cases)
 # All post-hoc source file hashes are recorded; original sources are not mutated.
 write(RES/'SOURCE_MANIFEST.json',SOURCES)
 write(RES/'final_audit.json',dict(passed=True,A_matched_checkpoints=len(A['matched']),A_controlled_gradients=len(A['controlled_gradients']),B_original_nested_steps_replayed=len(B['nested']),C_case_rows=len(cases),C_query_scenes=C0['independent_query_scenes'],new_features=False,new_losses=False,new_architecture=False,new_thresholds=False,new_checkpoint_choices=False,new_training=False,outer_test_used_for_selection=False,confirmation_access=False,D_acquisition_pending_GPU=True,CPU_threads=1,previous_contract=c.contract()))
 write(ROOT/'STATUS.json',dict(A='complete',B='complete',C='complete',E='complete',D='pending_GPU_no_acquisition',confirmation='sealed',complete_cached_phase=True))
 print('ABC_COMPLETE',flush=True)

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('stage',choices=['A','B','C','E','finish','all']);args=a.parse_args();registration()
 if args.stage=='all':
  for fn in [A,B,C,E,finish]:fn()
 else:globals()[args.stage]()
