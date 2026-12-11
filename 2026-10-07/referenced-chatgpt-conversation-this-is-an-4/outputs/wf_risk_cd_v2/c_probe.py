"""One-thread query-specific correction; frozen weights/features/queries."""
from pathlib import Path
import os,sys,json,hashlib,time,csv
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_WAIT_POLICY']='PASSIVE';os.environ['KMP_BLOCKTIME']='0'
from common import ROOT,read,sha,write,register
OLD=ROOT.parent/'wf_risk_failure_attribution';SNAP=OLD/'C_snapshot';WORKSPACE=ROOT.parents[1]
sys.path.insert(0,str(WORKSPACE/'work/torch271'))
import numpy as np,torch
from scipy.spatial.distance import cdist
from functools import lru_cache
torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
assert torch.__version__=='2.7.1+cpu' and np.__version__=='2.0.2'
sys.path.insert(0,str(SNAP/'selector_listwise_v1'));from shared_ranker import ranker
PLAN=read(ROOT/'plan.json');RESULT=ROOT/'C_results';MANIFEST=read(SNAP/'C_INPUT_MANIFEST.json');SOURCES={}
SC=SNAP/'selector_selection_conditioned_v1';PREV=SNAP/'selector_risk_veto_v1';BASE=SNAP/'selector_listwise_v1'
def mapped(p):
 s=str(p).replace('\\','/');return SNAP/s[len('/root/autodl-tmp/'):] if s.startswith('/root/autodl-tmp/') else Path(p)
def source(p):
 p=mapped(p);rel=p.relative_to(SNAP).as_posix() if p.is_relative_to(SNAP) else None;h=sha(p)
 if rel in MANIFEST:assert MANIFEST[rel]==h
 key=rel or str(p)
 if key in SOURCES:assert SOURCES[key]==h
 SOURCES[key]=h;return p
def npz(p):
 with np.load(source(p),allow_pickle=False) as z:return {k:z[k] for k in z.files}
@lru_cache(256)
def gain(s):return npz(BASE/'inputs/gains/WF'/(s+'.npz'))
def modelpath(arm,ctx):
 root=PREV/'results'/ctx['stage']/'risk' if arm=='R0' else SC/'results'/ctx['stage']/arm
 return root/'WF'/str(ctx['fold'])/(ctx['pair'] or '')/str(ctx['seed'])
def percentile(values,q):return float((np.sum(values<q)+.5*np.sum(values==q))/len(values)*100) if len(values) else None
def eligible_reference_ids(ids,records,query_id):return [s for s in ids if records[s]!=records[query_id]]
def jackknife_percentile(ds,baseline,k=10):
 ds=np.asarray(ds);baseline=np.asarray(baseline)
 if len(ds)<k+1 or not len(baseline) or not np.isfinite(ds).all():return None
 ds=np.sort(ds);n=len(ds);return ((n-k)*percentile(baseline,ds[k-1])+k*percentile(baseline,ds[k]))/n
def represent(m,state,x):
 with torch.inference_mode():
  t=torch.from_numpy(x);ln=m.net[0](t);hidden=m.net[1:5](ln);v=m.net[5](hidden).squeeze(-1)
  if state['constant_logit'] is not None:v=torch.full_like(v,state['constant_logit'])
 return [x.astype(np.float64),ln.numpy().astype(np.float64),hidden.numpy().astype(np.float64),v.numpy().reshape(-1,1).astype(np.float64)]
def identity(s,ix):
 z=gain(s);o,i=divmod(ix,len(z['in_tokens']));return dict(out_token=str(z['out_tokens'][o]),in_token=str(z['in_tokens'][i]))
def main():
 reg=register();RESULT.mkdir(exist_ok=True);started=time.time()
 packet=read(OLD/'C_INPUT_DELIVERY.json');assert sha(OLD/'C_inputs.zip')==packet['sha256']
 for n,h in MANIFEST.items():assert sha(SNAP/n)==h
 panel=read(source(BASE/'inputs/panel.json'));records={e['scene_id']:e['group'] for e in panel['entries']};records.update({e['scene_id']:e['group'] for e in read(source(SC/'development/SF_extraction.json'))['entries']})
 contexts=read(source(SNAP/'selector_wf_risk_failure_attribution_v1/results/C_query_registration.json'))['contexts'];choices=read(source(SC/'results/checkpoint_choices.json'))
 assert len(contexts)==46 and len({q['scene_id'] for x in contexts for q in x['queries']})==4
 old=read(OLD/'results/C.json');oldmap={(r['stage'],r['arm'],r['fold'],r['pair'],r['seed'],r['step'],r['scene_id'],r['query_action_index'],r['layer'],r['library']):r for r in old['cases']};rows=[]
 for nctx,ctx in enumerate(contexts):
  f=ctx['fold'];seed=ctx['seed'];pair=ctx['pair'];reference=modelpath('R1',ctx);meta=read(source(reference/'complete.json'));ids=meta['train_ids'];proof={r['scene_id']:r for r in read(source(reference/'weight_provenance.json'))}
  assert set(proof)==set(ids)
  prefix=PREV/'results/deep_features/WF'/str(f)/pair if ctx['stage']=='deep' else BASE/'inputs/outer_features/WF'/str(f)
  xs={s:npz(prefix/'train'/(s+'.npz'))['X'] for s in ids};top={}
  for s in ids:
   pr=proof[s];assert s not in pr['policy_train_ids'] and s not in pr['policy_checkpoint_selection_ids'];assert set(pr['policy_train_ids'])<=set(ids);b=npz(pr['policy_source'])['scores'];assert sha(mapped(pr['policy_source']))==pr['policy_source_sha256'];top[s]=int(b.argmax()) if len(b) and b.max()>0 else None
  queries=ctx['queries'];qx=[]
  for q in queries:
   s=q['scene_id'];p=SC/'development/features/WF'/str(f)/(s+'.npz') if q['part']=='development' else prefix/q['part']/(s+'.npz');x=npz(p)['X'];qx.append(x[q['index']]);assert q['part']=='train' or s not in ids
  qx=np.stack(qx);anchors=[(s,i) for s,i in top.items() if i is not None and gain(s)['D'].ravel()[i]>=-.5];rawpoints=np.concatenate([qx,np.stack([xs[s][i] for s,i in anchors])]) if anchors else qx;nq=len(queries)
  allindices={};topindices={};dup={}
  for s in ids:
   _,first=np.unique(xs[s],axis=0,return_index=True);allindices[s]=np.sort(first);topindices[s]=np.array([] if top[s] is None else [top[s]],dtype=int)
   dup[s]=np.stack([np.all(xs[s]==point,axis=1) for point in rawpoints])
  xx=np.concatenate([xs[s] for s in ids]);offset=np.r_[0,np.cumsum([len(xs[s]) for s in ids])]
  for arm in PLAN['arms']:
   root=modelpath(arm,ctx);rm=read(source(root/'complete.json'));assert rm['train_ids']==ids
   steps=PLAN['checkpoints'] if ctx['stage']=='deep' else [choices['outer_steps'][arm]['WF'][str(f)]]
   for step in steps:
    out=RESULT/'cases'/f"{ctx['stage']}_{arm}_{f}_{pair}_{seed}_{step}.json"
    if out.exists():saved=read(out);assert all(x['contract']==reg['files'] for x in saved);rows.extend(saved);continue
    pt=source(root/str(step)/'model.pt');project=PREV if arm=='R0' else SC;assert sha(pt)==rm['files'][pt.relative_to(project).as_posix()]
    state=torch.load(pt,map_location='cpu',weights_only=True);m=ranker();m.load_state_dict(state['state_dict']);m.eval();assert sum(p.numel() for p in m.parameters())==14321
    space=represent(m,state,xx);refs={s:[v[offset[i]:offset[i+1]] for v in space] for i,s in enumerate(ids)};qr=represent(m,state,qx);pointspaces=[np.concatenate([qr[l],np.stack([refs[s][l][i] for s,i in anchors])]) if anchors else qr[l] for l in range(4)];batch=[]
    for layer,label in enumerate(['pre_LN184','learned_LN184','hidden32_SiLU','risk_logit']):
     for library,indexmap in [('all_legal_actions',allindices),('crossfit_BTop1',topindices)]:
      minima={};nearestix={};safemin={};catmin={};finiteids=[]
      for s in ids:
       ix=indexmap[s]
       if not len(ix):continue
       d=cdist(pointspaces[layer],refs[s][layer][ix]);d[dup[s][:,ix]]=np.inf;j=d.argmin(1);minima[s]=d[np.arange(len(d)),j];nearestix[s]=ix[j];y=gain(s)['D'].ravel()[ix]<-.5
       safemin[s]=d[:,~y].min(1) if (~y).any() else np.full(len(d),np.inf);catmin[s]=d[:,y].min(1) if y.any() else np.full(len(d),np.inf);finiteids.append(s)
      for qi,q in enumerate(queries):
       sid=q['scene_id'];eligible=eligible_reference_ids(finiteids,records,sid);ds=np.array([minima[s][qi] for s in eligible]);order=np.argsort(ds,kind='stable');validorder=[int(i) for i in order if np.isfinite(ds[i])];k=PLAN['k'];neighbors=[]
       for i in validorder[:k]:
        s=eligible[i];ix=int(nearestix[s][qi]);neighbors.append(dict(scene_id=s,recording=records[s],action_index=ix,D=float(gain(s)['D'].ravel()[ix]),distance=float(ds[i]),**identity(s,ix)))
       baseline=[];baseline_counts=[];anchorrecords=[]
       for ai,(s,_) in enumerate(anchors):
        if records[s]==records[sid] or s not in eligible:continue
        available=[t for t in eligible if records[t]!=records[s]];ad=np.sort([minima[t][nq+ai] for t in available if np.isfinite(minima[t][nq+ai])]);baseline_counts.append(len(ad))
        if len(ad)>=k:baseline.append(float(ad[k-1]));anchorrecords.append(dict(scene_id=s,kth_distance=float(ad[k-1]),effective_reference_count=len(ad)))
       baseline=np.array(baseline);fullk=neighbors[-1]['distance'] if len(neighbors)==k else None;matching_ok=bool(baseline_counts) and all(n==len(eligible)-1 for n in baseline_counts) and np.isfinite(ds).all()
       matched=jackknife_percentile(ds,baseline,k) if matching_ok else None
       # Exact legacy-compatible SHA drop permits a pure query-exclusion contrast.
       drop=min(eligible,key=lambda s:hashlib.sha256(('distance_reference_size_v1|'+s).encode()).digest()) if anchors and eligible else None
       legacy=[i for i in validorder if eligible[i]!=drop];legacyk=float(ds[legacy[k-1]]) if len(legacy)>=k else None
       rv=[];rw=[]
       for s in eligible:
        inds=indexmap[s];keep=inds[~dup[s][qi,inds]]
        if len(keep):rv.extend(refs[s][3][keep,0]);rw.extend(np.full(len(keep),1/len(keep)))
       rv=np.asarray(rv);rw=np.asarray(rw);score=float(qr[3][qi,0]);rank=float((rw[rv<score].sum()+.5*rw[rv==score].sum())/rw.sum()*100) if len(rv) else None
       catids=[s for s in eligible if (gain(s)['D'].ravel()[indexmap[s]]<-.5).any()];selectedcat=[s for s in eligible if top[s] is not None and gain(s)['D'].ravel()[top[s]]<-.5]
       key=(ctx['stage'],arm,f,pair,seed,step,sid,q['index'],label,library);prev=oldmap[key];assert abs(score-prev['risk_logit'])<2e-5
       rec=dict(stage=ctx['stage'],arm=arm,fold=f,pair=pair,seed=seed,step=step,scene_id=sid,recording=records[sid],query_action_index=q['index'],query_D=q['D'],query_kind=q['kind'],risk_training_saw_query=sid in ids,policy_train_size=q['policy_train_size'],layer=label,library=library,k=k,reference_ids=eligible,reference_scene_count=len(eligible),effective_query_reference_count=int(np.isfinite(ds).sum()),reference_cat_scenes=catids,reference_selected_cat_scenes=selectedcat,reference_cat_scene_count=len(catids),neighbors=neighbors,full_kth_distance=fullk,full_percentile_unmatched_size=percentile(baseline,fullk) if fullk is not None else None,size_matched_jackknife_percentile=matched,jackknife_undefined_reason=None if matched is not None else 'insufficient_safe_anchors_or_nonmatching_effective_scene_counts',baseline_reference_count_range=[min(baseline_counts),max(baseline_counts)] if baseline_counts else None,safe_anchors=anchorrecords,legacy_SHA_dropped_scene=drop,legacy_SHA_dropped_cat=drop in catids if drop else False,legacy_SHA_matched_kth_distance=legacyk,legacy_SHA_matched_percentile=percentile(baseline,legacyk) if legacyk is not None else None,old_v1_distance_percentile=prev['distance_percentile_vs_safe_Top1'],old_v1_reference_scenes=len(prev['training_reference_ids']),old_v1_reference_cat_scene_count=prev.get('reference_positive_scene_count'),risk_logit=score,old_v1_risk_logit=prev['risk_logit'],risk_logit_difference=abs(score-prev['risk_logit']),risk_rank_percentile=rank,old_v1_risk_rank_percentile=prev['scene_equal_risk_rank_percentile'],neighbor_cat_fraction=float(np.mean([n['D']<-.5 for n in neighbors])) if neighbors else None,nearest_cat_distance=min((float(catmin[s][qi]) for s in eligible),default=np.inf),nearest_noncat_distance=min((float(safemin[s][qi]) for s in eligible),default=np.inf),checkpoint_constant_fallback=state['constant_logit'] is not None,no_normalizer_change=True,confirmation_used=False,contract=reg['files'])
       for name in ['nearest_cat_distance','nearest_noncat_distance']:
        if not np.isfinite(rec[name]):rec[name]=None
       batch.append(rec)
    write(out,batch);rows.extend(batch)
   print('C_QUERY_SPECIFIC_CONTEXT',nctx+1,len(contexts),arm,len(queries),flush=True)
 assert len(rows)==5208 and len({r['scene_id'] for r in rows})==4
 for r in rows:
  assert len(r['neighbors'])==10 and len({n['scene_id'] for n in r['neighbors']})==10
  assert r['recording'] not in {records[s] for s in r['reference_ids']}
  # Every other nonempty training scene remains eligible; no class-based omission.
 write(RESULT/'C.json',dict(cases=rows,contexts=46,query_scenes=sorted({r['scene_id'] for r in rows}),no_model_refits=True,CPU_threads=1,seconds=time.time()-started,packet_sha256=packet['sha256'],registration=reg,old_A_B_unchanged=True,confirmation_access=False))
 write(RESULT/'SOURCE_MANIFEST.json',SOURCES);write(RESULT/'complete.json',dict(passed=True,rows=len(rows),contexts=46,query_only_recording_exclusion=True,no_model_refits=True,confirmation_used=False,seconds=time.time()-started))
 print('C_CORRECTION_COMPLETE',len(rows),flush=True)
if __name__=='__main__':main()
