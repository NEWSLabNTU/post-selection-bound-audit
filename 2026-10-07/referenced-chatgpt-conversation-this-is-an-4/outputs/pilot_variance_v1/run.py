"""Native extraction and frozen A evaluation, isolated backbone process."""
import os,sys,json,hashlib,sqlite3,traceback
from pathlib import Path
os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1';os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
R=Path(__file__).resolve().parent;P=R.parent
def read(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix('.partial');t.write_text(json.dumps(v,indent=2,allow_nan=False),encoding='utf-8');t.replace(p)
def main(name,stage):
 reg=read(R/'REGISTRATION.json')
 repairs=read(R/'CODE_REPAIRS.json') if (R/'CODE_REPAIRS.json').exists() else {}
 for n,h in reg['files_SHA256'].items():assert sha(R/n)==repairs.get(n,{}).get('current_SHA256',h)
 assert sha(P/'local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json')==reg['scope_SHA256']
 plan=read(R/'plan.json');tm=read(R/'teacher_manifest.json');ids=set(plan['pilot20'] if stage==20 else plan['pilot40']);queue=[q for q in plan['queue'] if q['group'] in ids]
 spec=tm['specs'][name];os.chdir(spec['project_root'])
 sys.path.insert(0,str(P/'selector_selection_conditioned_v1/dev_vendor'));sys.path.insert(0,str(P/'selector_risk_veto_v1/vendor'));sys.path.insert(0,str(P/'selector_listwise_v1'));sys.path.insert(0,str(P/'selector_selection_conditioned_v1'));sys.path.insert(0,str(P/'confirmation_experiment_v1'))
 # The old risk vendor contains an earlier cross_backbone package. Prefer the
 # audited adapters package; feature/donor vendors remain available below it.
 sys.path.insert(0,str(P/'selector_selection_conditioned_v1/dev_vendor'))
 import numpy as np,torch
 assert torch.cuda.is_available(),'GPU required for frozen backbone pilot; no silent CPU substitution'
 torch.set_num_threads(1);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
 from cross_backbone.features import build184,select
 from cross_backbone.legacy_core import future_features
 from skill_context_selector_v2.motion import load as motion_load,predict
 from shared_ranker import ranker
 from dev_acquisition import present
 adapter=(SkillFormerAdapter if name=='SF' else WayformerAdapter)(spec,'cuda:0',20261006);torch.set_num_threads(1);K=adapter.get_K()
 import Wayformer.wf_dataset as module
 if name=='SF':
  from confirmation_experiment_v1.extract import native_runtime
  runtime=native_runtime(spec['project_root'])
 else:
  from cross_backbone.extract_wayformer import collect_with_tokens
 from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
 from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
 from nuplan.database.nuplan_db.lidar_pc import LidarPc
 # SDK incorrectly calls .hex() on nullable shard-boundary prev/next tokens.
 # Decode SQL NULL as None; do not change timestamps or observations.
 original_row_decoder=LidarPc.from_db_row
 token_fields=['token','next_token','prev_token','ego_pose_token','lidar_token','scene_token']
 def nullable_row_decoder(cls,row):
  keys=set(row.keys());values={k:(row[k].hex() if k in keys and row[k] is not None else None) for k in token_fields}
  values.update({k:row[k] if k in keys else None for k in ['filename','timestamp']})
  return cls(**values)
 sample={k:b'12345678' for k in token_fields};sample.update(filename='fixture',timestamp=10)
 assert original_row_decoder(sample)==nullable_row_decoder(LidarPc,sample)
 sample['prev_token']=None;assert nullable_row_decoder(LidarPc,sample).prev_token is None
 LidarPc.from_db_row=classmethod(nullable_row_decoder)
 base=read(P/'selector_selection_conditioned_v1/development/plan.json')
 if not Path(base['map_root']).is_dir():
  base['map_root']=str(P/'wf_risk_cd_gpu_v3/inputs/maps')
  stage_manifest=read(P/'wf_risk_cd_gpu_v3/STAGING_MANIFEST.json')
  for asset in stage_manifest['files']:
   if asset['relative'].startswith('inputs/maps/'):
    assert sha(P/'wf_risk_cd_gpu_v3'/asset['relative'])==asset['sha256'],'Staged map changed'
  assert Path(base['map_root'],'nuplan-maps-v1.0.json').is_file()
 protocol=read(P/'selector_risk_veto_v1/assets/motion_protocol.json');protocol['model']['vae_weights']=str(P/'selector_risk_veto_v1/assets/vae_weights.pt');protocol['model']['z_stats']=str(P/'selector_risk_veto_v1/assets/z_stats.pt')
 for field,key in [('vae_weights','vae_sha256'),('z_stats','z_stats_sha256')]:assert sha(protocol['model'][field])==protocol[key]
 donors={}
 for d in tm['donors']:
  assert sha(d['path'])==d['sha256'];donors[d['fold']]=motion_load(d['path'],protocol,'cpu')
 policies=[]
 for p in tm['policies']:
  if p['model']==name:
   assert p['objective']=='A' and sha(p['checkpoint'])==p['sha256'];m=ranker();state=torch.load(p['checkpoint'],map_location='cpu',weights_only=True);m.load_state_dict(state['state_dict'],strict=True);m.eval().requires_grad_(False);policies.append((p,m))
 assert len(policies)==15
 write(R/(name+'_runtime.json'),dict(cuda=True,device=torch.cuda.get_device_name(),GPU_memory=torch.cuda.get_device_properties(0).total_memory,torch=torch.__version__,new_training=False,confirmation_used=False))
 for number,q in enumerate(queue):
  folder=R/'results'/name/q['scene_id'];done=folder/'complete.json'
  if done.exists():
   assert read(done)['status'] in ['passed','no_swap'];continue
  out=dict(scene_id=q['scene_id'],group=q['group'],city=q['city'],model=name,K=K,status='technical_failure',window_in_denominator=True)
  try:
   assert Path(q['file']).parent.name=='ordinary_development' and q['group'] in ids
   if int(q['N_upper'])<=K:
    out.update(status='no_swap',U=0.,policies=[dict(policy_id=p['policy_id'],U=0.,action_index=None) for p,m in policies],reason='capacity upper bound <=K; no legal membership change');write(done,out);continue
   # Native SDK queries l.map_version AS map_name, not the human city label.
   con=sqlite3.connect(Path(q['file']).as_uri()+'?mode=ro',uri=True);location=con.execute('SELECT map_version FROM log').fetchone()[0];con.close()
   scenario=NuPlanScenario(data_root=str(Path(q['file']).parent),log_file_load_path=q['file'],initial_lidar_token=q['scene_id'].split('__')[0],initial_lidar_timestamp=int(q['timestamp_us']),scenario_type='unknown',map_root=base['map_root'],map_version=base['map_version'],map_name=location,scenario_extraction_info=None,ego_vehicle_parameters=get_pacifica_parameters())
   assert int(scenario.get_time_point(0).time_us)==int(q['timestamp_us'])
   folder.mkdir(parents=True,exist_ok=True)
   if name=='SF':
    poolfile=folder/'pools'/(q['scene_id']+'.npz')
    if not poolfile.exists():runtime['extract_scenario'](scenario,folder/'pools',0)
    with np.load(poolfile,allow_pickle=False) as z:a={k:z[k] for k in z.files}
    meta=read(poolfile.with_suffix('.json'));tokens=meta['agent_tokens']
   else:
    proc=module.data_processor(scenario);pool,tokens,dist,cap=collect_with_tokens(module,proc);baseline=proc.collect_agents();assert np.array_equal(np.concatenate([baseline[0][None],pool[:K]]),baseline)
    a=dict(pool=pool,ego=baseline[0],matrix=proc.get_map_features(),labels=proc.collect_future(),baseline_agents=baseline)
   N=len(tokens);assert int(q['N_lower'])<=N<=int(q['N_upper']) and N>K
   inp=present(scenario,a,tokens);a=inp
   # Whitelist motion/ranker inputs: future labels cannot enter either.
   observed={n:a[n] for n in ['pool','ego','present','history_times','ego_present','skill_eligible']};assert 'labels' not in observed
   scene=dict(entry=dict(q,scenario_token=q['scene_id'].split('__')[0]),arrays=a,metadata=dict(agent_tokens=tokens,native_order=tokens))
   baseline=tuple(tokens[:K]);one=adapter.evaluate_subset(scene,baseline);repeat=adapter.evaluate_subset(scene,baseline);rev=adapter.evaluate_subset(scene,tuple(reversed(baseline)))
   assert np.max(np.abs(one['prediction']-repeat['prediction']))<=1e-5 and np.max(np.abs(one['prediction']-rev['prediction']))<=1e-5
   if name=='WF':native=adapter.predict_native_baseline(scene)
   else:
    with torch.inference_mode():native=adapter.native.model.net.predict([dict(agents=a['baseline_agents'],matrix=a['matrix'],token=q['scene_id'])],adapter.native.model.device)[0].cpu().numpy()
   assert np.max(np.abs(one['prediction']-native))<=1e-5,'Native no-op output differs'
   selected=[]
   for f in range(5):
    d=future_features(observed,predict(donors[f],observed)).astype(np.float32);x=build184(observed,d,K);assert x.shape==(K*(N-K),184)
    for p,m in policies:
     if p['fold']!=f:continue
     with torch.inference_mode():scores=m(torch.from_numpy(x)).numpy()
     idx,ranks=select(scores,N,K);assert len(ranks)==len(set(ranks))==K
     selected.append((p,idx,tuple(tokens[r] for r in ranks)))
   evaluated={None:one};rows=[]
   for p,idx,subset in selected:
    if idx not in evaluated:
     r=adapter.evaluate_subset(scene,subset);again=adapter.evaluate_subset(scene,subset);assert np.max(np.abs(r['prediction']-again['prediction']))<=1e-5;evaluated[idx]=r
    J=evaluated[idx]['J'];rows.append(dict(policy_id=p['policy_id'],fold=p['fold'],seed=p['seed'],action_index=idx,U=one['J']-J,J=J))
   assert len(rows)==15 and np.isfinite([r['U'] for r in rows]).all()
   out.update(status='passed',N=N,U=float(np.mean([r['U'] for r in rows])),J0=one['J'],policies=rows,unique_selected_swaps=len(evaluated)-1,future_GT_only_metrics=True,donor_policy_frozen=True,same_K=True,native_noop=True,repeat=True,ordering=True)
   write(done,out);print('PILOT',name,stage,number,q['scene_id'],out['status'],flush=True)
  except Exception as e:
   out.update(error=type(e).__name__+': '+str(e),traceback=traceback.format_exc());write(done,out);print('TECHNICAL_FAILURE',name,q['scene_id'],out['error'],flush=True);raise
 write(R/(name+str(stage)+'_complete.json'),dict(complete=True,recordings=len(ids),windows=len(queue),no_new_training=True,sealed_used=False))
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
