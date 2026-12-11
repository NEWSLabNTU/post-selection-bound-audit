"""Native preprocessing, own exhaustive gains and frozen observable features."""
import os,sys,time,sqlite3,traceback
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
from common import *
def metrics(m,gt):
 import numpy as np
 d=np.linalg.norm(m.astype(np.float64)-gt[None,:,:2].astype(np.float64),axis=-1)
 return dict(top1_ADE=float(d.mean(1)[0]),minADE=float(d.mean(1).min()),top1_FDE=float(d[0,-1]),minFDE=float(d[:,-1].min()),MR=float(d[:,-1].min()>2),MR1=float(d[0,-1]>2),modes=len(m))
def mapping(a,ranks,sid):
 import numpy as np
 return dict(agents=np.concatenate([a['ego'][None],a['pool'][list(ranks)]]),matrix=a['matrix'],token=sid.split('__')[0])
def modes_batch(ad,name,a,ranks,sid):
 import numpy as np,torch
 mm=[mapping(a,r,sid) for r in ranks]
 with torch.inference_mode():
  y=ad.native.model.net.predict(mm,ad.native.model.device) if name=='SF' else ad.model.model.predict(mm,ad.device,num_query=6)
 if name=='SF':y=y[:,None]
 y=y.detach().cpu().numpy()[...,:2];assert y.shape==(len(ranks),1 if name=='SF' else 6,30,2) and np.isfinite(y).all()
 return y
def native_one(ad,name,a,sid):
 import torch
 m=dict(agents=a['baseline_agents'],matrix=a['matrix'],token=sid.split('__')[0])
 with torch.inference_mode():
  y=ad.native.model.net.predict([m],ad.native.model.device) if name=='SF' else ad.model.model.predict([m],ad.device,num_query=1)[:,0]
 return y[0].detach().cpu().numpy()[...,:2]
def gains_J(ad,name,y,gt):
 import numpy as np,torch
 if name=='WF':return np.linalg.norm(y[:,0].astype(np.float64)-gt[None,:,:2].astype(np.float64),axis=-1).mean(1)
 with torch.inference_mode():
  a=torch.as_tensor(y[:,0],device=ad.native.model.device);b=torch.as_tensor(gt[:,:2],device=ad.native.model.device)
  return torch.linalg.vector_norm(a-b[None],dim=-1).mean(-1).cpu().numpy().astype(np.float64)
def main(name):
 import numpy as np,torch
 verify_registration();vendors();plan=read(ROOT/'plan.json');tm=read(ROOT/'teacher_manifest.json');spec=tm['specs'][name]
 assert torch.cuda.is_available(),'Frozen native data generation requires authorized GPU'
 torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
 from cross_backbone.features import build184
 from cross_backbone.legacy_core import future_features
 from skill_context_selector_v2.motion import load as load_motion,predict
 from dev_acquisition import present
 from shared_ranker import ranker
 ad=(SkillFormerAdapter if name=='SF' else WayformerAdapter)(spec,'cuda:0',20261006);torch.set_num_threads(2);k=ad.get_K();os.chdir(spec['project_root'])
 import Wayformer.wf_dataset as module
 if name=='SF':
  from confirmation_experiment_v1.extract import native_runtime
  runtime=native_runtime(spec['project_root'])
 else:
  from cross_backbone.extract_wayformer import collect_with_tokens
 from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
 from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
 from nuplan.database.nuplan_db.lidar_pc import LidarPc
 original=LidarPc.from_db_row;fields=['token','next_token','prev_token','ego_pose_token','lidar_token','scene_token']
 def nullsafe(cls,row):
  keys=set(row.keys());d={f:(row[f].hex() if f in keys and row[f] is not None else None) for f in fields};d.update({f:row[f] if f in keys else None for f in ['filename','timestamp']});return cls(**d)
 sample={f:b'12345678' for f in fields};sample.update(filename='fixture',timestamp=10);assert original(sample)==nullsafe(LidarPc,sample);LidarPc.from_db_row=classmethod(nullsafe)
 oldbase=read(BASE/'selector_selection_conditioned_v1/development/plan.json');maproot=Path(oldbase['map_root'])
 if not maproot.is_dir():
  maproot=BASE/'wf_risk_cd_gpu_v3/inputs/maps';manifest=read(BASE/'wf_risk_cd_gpu_v3/STAGING_MANIFEST.json')
  for r in manifest['files']:
   if r['relative'].startswith('inputs/maps/'):assert sha(BASE/'wf_risk_cd_gpu_v3'/r['relative'])==r['sha256']
 protocol=donor_protocol();donors={}
 for d in tm['donors']:
  assert sha(d['path'])==d['sha256'];donors[d['fold']]=load_motion(d['path'],protocol,'cpu')
 policies=[]
 for p in tm['policies']:
  if p['model']==name:
   assert sha(p['checkpoint'])==p['sha256'];m=ranker();state=torch.load(p['checkpoint'],map_location='cpu',weights_only=True);m.load_state_dict(state['state_dict'],strict=True);m.eval().requires_grad_(False);policies.append((p,m))
 assert len(policies)==15
 started=time.time();total=0;status=[]
 write(ROOT/(name+'_runtime.json'),dict(torch=torch.__version__,GPU=torch.cuda.get_device_name(),CUDA=True,device='cuda:0',TF32=False,PID=os.getpid(),sealed_access=False))
 for number,q in enumerate(plan['queue']):
  sid=q['scene_id'];folder=ROOT/'data'/name/sid;done=folder/'complete.json'
  if done.exists() and read(done)['status'] in ['passed','no_swap']:
   old=read(done)
   for n,h in old['files'].items():assert sha(folder/n)==h
   total+=old['actions'];status.append(old['status']);continue
  started_scene=time.time();folder.mkdir(parents=True,exist_ok=True)
  try:
   assert q['group'] in plan['groups'] and Path(q['file']).parent.name=='ordinary_development'
   con=sqlite3.connect(Path(q['file']).as_uri()+'?mode=ro',uri=True);city=con.execute('SELECT map_version FROM log').fetchone()[0];con.close()
   s=NuPlanScenario(data_root=str(Path(q['file']).parent),log_file_load_path=q['file'],initial_lidar_token=sid.split('__')[0],initial_lidar_timestamp=q['timestamp_us'],scenario_type='unknown',map_root=str(maproot),map_version=oldbase['map_version'],map_name=city,scenario_extraction_info=None,ego_vehicle_parameters=get_pacifica_parameters())
   assert int(s.get_time_point(0).time_us)==q['timestamp_us']
   if name=='SF':
    poolfile=folder/'pools'/(sid+'.npz')
    if not poolfile.exists():runtime['extract_scenario'](s,folder/'pools',0)
    a=npz(poolfile);meta=read(poolfile.with_suffix('.json'));tokens=meta['agent_tokens']
   else:
    proc=module.data_processor(s);pool,tokens,dist,cap=collect_with_tokens(module,proc);baseline=proc.collect_agents();assert np.array_equal(np.concatenate([baseline[0][None],pool[:k]]),baseline)
    a=dict(pool=pool,ego=baseline[0],matrix=proc.get_map_features(),labels=proc.collect_future(),baseline_agents=baseline)
   n=len(tokens);assert q['N_lower']<=n<=q['N_upper'];a=present(s,a,tokens) if n>k else a
   save_npz(folder/'native.npz',**a)
   baseline=tuple(range(min(k,n)));y0=modes_batch(ad,name,a,[baseline],sid);yr=modes_batch(ad,name,a,[baseline],sid);native=native_one(ad,name,a,sid)
   repeat_error=float(np.max(np.abs(y0-yr)));native_error=float(np.max(np.abs(y0[0,0]-native)));assert max(repeat_error,native_error)<=plan['repeat_tolerance']
   j0=float(gains_J(ad,name,y0,a['labels'])[0]);count=k*max(0,n-k);j1=np.empty(count,np.float64);metric_keys=['minADE','minFDE','MR','top1_FDE','MR1'];supp={key:np.empty(count,np.float64) for key in metric_keys}
   if n>k:
    scene=dict(entry=dict(q,scenario_token=sid.split('__')[0]),arrays=a,metadata=dict(agent_tokens=tokens,native_order=tokens))
    rev=ad.evaluate_subset(scene,tuple(reversed(tokens[:k])));assert np.max(np.abs(rev['prediction']-y0[0,0]))<=plan['repeat_tolerance']
    for offset in range(0,count,plan['gain_batch']):
     rr=[]
     for index in range(offset,min(offset+plan['gain_batch'],count)):
      o,i=divmod(index,n-k);r=tuple(sorted(set(range(k))-{o}|{k+i}));assert len(set(r))==len(r)==k;rr.append(r)
     yy=modes_batch(ad,name,a,rr,sid);j1[offset:offset+len(rr)]=gains_J(ad,name,yy,a['labels'])
     for ix,ym in enumerate(yy):
      mt=metrics(ym,a['labels'])
      for key in metric_keys:supp[key][offset+ix]=mt[key]
    singleton_error=0.
    for index in sorted({0,count//2,count-1}):
     o,i=divmod(index,n-k);r=tuple(sorted(set(range(k))-{o}|{k+i}));one=modes_batch(ad,name,a,[r],sid)
     singleton_error=max(singleton_error,abs(float(gains_J(ad,name,one,a['labels'])[0])-j1[index]))
     if name=='WF':
      canonical=ad.evaluate_subset(scene,tuple(tokens[j] for j in r))
      assert np.max(np.abs(canonical['prediction']-one[0,0]))<=plan['repeat_tolerance'],'Top6 first differs from original Top1 query'
    assert singleton_error<=plan['batch_singleton_tolerance_m'],'Batch vs singleton numeric contract fails'
   else:singleton_error=0.
   d=j0-j1;save_npz(folder/'gains.npz',D=d,J1=j1,**supp);oldpol=[]
   for f in range(5):
    if n>k:
     obs={key:a[key] for key in ['pool','ego','present','history_times','ego_present','skill_eligible']};assert 'labels' not in obs
     dd=future_features(obs,predict(donors[f],obs)).astype(np.float32);x=build184(obs,dd,k)
    else:x=np.empty((0,184),np.float32)
    save_npz(folder/f'features{f}.npz',X=x)
    for p,m in policies:
     if p['fold']!=f:continue
     with torch.inference_mode():score=m(torch.from_numpy(x)).numpy()
     idx,approx=utility(score,d);oldpol.append(dict(policy_id=p['policy_id'],fold=f,seed=p['seed'],action_index=idx,batch_U=approx))
   cache={None:(j0,metrics(y0[0],a['labels']))}
   for idx in sorted({r['action_index'] for r in oldpol if r['action_index'] is not None}):
    o,i=divmod(idx,n-k);rr=tuple(sorted(set(range(k))-{o}|{k+i}));ym=modes_batch(ad,name,a,[rr],sid);jj=float(gains_J(ad,name,ym,a['labels'])[0]);assert abs(jj-j1[idx])<=plan['batch_singleton_tolerance_m'];cache[idx]=(jj,metrics(ym[0],a['labels']))
    if name=='WF':assert np.max(np.abs(ad.predict_subset(scene,tuple(tokens[j] for j in rr))-ym[0,0]))<=plan['repeat_tolerance']
   for r in oldpol:r.update(U=j0-cache[r['action_index']][0],metrics=cache[r['action_index']][1])
   prior=BASE/'pilot_variance_v1/results'/name/sid/'complete.json';pilot_error=None
   if prior.exists():
    pp=read(prior);by={r['policy_id']:r for r in pp['policies']};pilot_error=max(abs(r['U']-by[r['policy_id']]['U']) for r in oldpol);assert pilot_error<=plan['batch_singleton_tolerance_m']
   files=['native.npz','gains.npz']+[f'features{f}.npz' for f in range(5)]
   row=dict(scene_id=sid,group=q['group'],city=q['city'],model=name,N=n,K=k,actions=count,status='passed' if count else 'no_swap',J0=j0,baseline_metrics=metrics(y0[0],a['labels']),tokens=tokens,old_policies=oldpol,G1=max(0.,float(d.max())) if count else 0.,beneficial_fraction=float((d>plan['epsilon']).mean()) if count else None,random_mean_gain=float(d.mean()) if count else 0.,oracle_top5_mean_gain=float(np.sort(d)[-max(1,int(np.ceil(.05*count))):].mean()) if count else 0.,sanity=dict(native=native_error,repeat=repeat_error,batch_singleton=singleton_error,pilot_replay=pilot_error,ordering=True,sameK=True),files={n:sha(folder/n) for n in files},GT_only_labels=True,frozen_donors=True,seconds=time.time()-started_scene)
   write(done,row);total+=count;status.append(row['status']);write(ROOT/(name+'_data_progress.json'),dict(completed=number+1,total=994,actions=total,elapsed_s=time.time()-started,last_scene=sid,status='running'));print('DATA',name,number+1,sid,n,count,round(time.time()-started_scene,2),flush=True)
  except Exception as e:
   write(folder/'failure.json',dict(scene_id=sid,error=repr(e),traceback=traceback.format_exc(),no_substitution=True));raise
 write(ROOT/(name+'_data_complete.json'),dict(passed=True,windows=len(status),actions=total,recordings=80,sealed_access=False,elapsed_s=time.time()-started))
 print('DATA_COMPLETE',name,total,flush=True)
if __name__=='__main__':main(sys.argv[1])

# ======================================================================================
# h_run_v1 additions. Everything above this line is a byte-identical copy of
# /root/autodl-tmp/data_size_learning_curve_v1/data.py (SHA256 in vendor_copies/COPY_SHA256.json).
# Only two operations are added below: translation (shift) and deletion. Input assembly stays
# mapping(): agents = [ego; pool[selected ranks]]; forwards stay modes_batch(); J stays gains_J()/metrics().
# ======================================================================================
def h_valid_frames(agent):
 # Same rule as cross_backbone/legacy_core.py:68-70 valid_rows(). A missing frame is the all-ones row
 # left by Wayformer/utils.py torch.ones((num_agents,T,9)); its class one-hot (columns 5:8) sums to 3.
 import numpy as np
 t=agent[:,5:8];return np.all((t==0)|(t==1),axis=1)&(t.sum(axis=1)==1)
def h_shift(a,rank,delta,theta):
 """Arrays dict with pool[rank] translated by delta*(cos theta, sin theta) on its valid history frames
 only (columns 0,1; ego frame; metres). Other columns, other agents, ego, map and ranks are untouched."""
 import numpy as np
 assert a['pool'].dtype==np.float32 and 0<=rank<len(a['pool'])
 pool=a['pool'].copy();v=h_valid_frames(pool[rank])
 pool[rank,v,0]=(pool[rank,v,0].astype(np.float64)+float(delta)*np.cos(float(theta))).astype(np.float32)
 pool[rank,v,1]=(pool[rank,v,1].astype(np.float64)+float(delta)*np.sin(float(theta))).astype(np.float32)
 b=dict(a);b['pool']=pool;return b
def h_delete(ranks,o):
 """Rank set minus o with order kept; mapping() then assembles K-1 agent rows, no refill."""
 r=tuple(x for x in ranks if x!=o);assert len(r)==len(ranks)-1;return r
