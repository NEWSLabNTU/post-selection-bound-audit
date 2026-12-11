"""Separate original SF/WF native extraction processes, never a joint import."""
import os,sys,argparse,traceback
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
from common import *

def save(p,**arrays):
 import numpy as np
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix('.partial')
 with tmp.open('wb') as f:np.savez_compressed(f,**arrays)
 tmp.replace(p)

def load(p):
 import numpy as np
 with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}

def main(mode,start,end,stride,offset):
 register();assert read(ROOT/'transfer_complete.json')['passed'] and read(ROOT/'teacher_manifest.json')['passed']
 import numpy as np,torch
 torch.set_num_threads(1)
 sc=ROOT.parent/'selector_selection_conditioned_v1';prior=read(sc/'development/plan.json');p=dict(prior,data_root=str(ROOT/'inputs'),map_root=str(ROOT/'inputs/maps'));queue=read(ROOT/'D_preparation/queue.json');stage=read(ROOT/'STAGING_MANIFEST.json');dbs={r['source']:r for r in stage['files'] if r['kind']=='development_database'}
 sys.path.insert(0,str(sc));from dev_acquisition import present
 if mode=='SF':
  sys.path.insert(0,str(ROOT.parent/'confirmation_experiment_v1'));from confirmation_experiment_v1.extract import native_runtime,native_scenario
  runtime=native_runtime(p['models']['SF']['project_root'])
 else:
  sys.path.insert(0,str(sc/'dev_vendor'));project=read(ROOT/'teacher_manifest.json')['WF_spec']['project_root'];sys.path.insert(0,project)
  from cross_backbone.extract_wayformer import collect_with_tokens
  import Wayformer.wf_dataset as module
  import utils.common_utils as helpers
  from dataclasses import replace
  from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_builder import NuPlanScenarioBuilder
  from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioMapping
  from nuplan.planning.scenario_builder.scenario_filter import ScenarioFilter
  from nuplan.planning.utils.multithreading.worker_parallel import SingleMachineParallelExecutor
  assert int(module.config.NUM_AGENTS)==19
 for index in range(start+offset,min(end,len(queue)),stride):
  original=queue[index];sid=original['scene_id'];folder=ROOT/'native'/mode/sid;done=folder/'complete.json'
  if done.exists():
   row=read(done)
   for name,h in row.get('files',{}).items():assert sha(folder/name)==h
   continue
  row=dict(scene_id=sid,group=original['group'],queue_index=index,mode=mode,status='technical_failure',candidate=original)
  try:
   source=dbs[original['database']];db=ROOT/source['relative'];assert (db.stat().st_size,db.stat().st_mtime_ns)==(original['database_bytes'],original['database_mtime_ns']);assert original['group'] in stage['development_groups'] and original['group'] not in stage['reserved_confirmation_groups']
   c=dict(original,database=str(db));folder.mkdir(parents=True,exist_ok=True)
   if mode=='SF':
    from types import SimpleNamespace
    scenario=native_scenario(c,p,SimpleNamespace(map_root=p['map_root'],map_version=p['map_version']),runtime)
    if scenario is None:raise ValueError('Exact token filtered by original SF builder')
    runtime['extract_scenario'](scenario,folder/'pools',0);pool=folder/'pools'/(sid+'.npz');a=load(pool);meta=read(pool.with_suffix('.json'));tokens=meta['agent_tokens'];assert meta['timestamp_us']==int(scenario.get_time_point(0).time_us)
    cap=None
   else:
    builder=NuPlanScenarioBuilder(data_root=p['data_root'],map_root=p['map_root'],sensor_root=None,db_files=[str(db)],map_version=p['map_version'],scenario_mapping=ScenarioMapping(scenario_map=helpers.get_scenario_map(),subsample_ratio_override=.5))
    filt=replace(ScenarioFilter(*helpers.get_filter_parameters(None,None,False)),scenario_types=[c['scenario_type']],scenario_tokens=[c['scenario_token']],num_scenarios_per_type=None,limit_total_scenarios=None,shuffle=False,remove_invalid_goals=False)
    found=[s for s in builder.get_scenarios(filt,SingleMachineParallelExecutor(use_process_pool=False)) if str(s.token)==c['scenario_token']];assert len(found)==1,'Exact token missing or ambiguous'
    scenario=found[0];proc=module.data_processor(scenario);pool,tokens,dist,cap=collect_with_tokens(module,proc);baseline=proc.collect_agents()
    if len(tokens)<19:raise ValueError('WF native candidate N below K19: '+str(len(tokens)))
    assert np.array_equal(np.concatenate([baseline[0][None],pool[:19]]),baseline),'Native WF Top19 changed'
    a=dict(pool=pool,ego=baseline[0],matrix=proc.get_map_features(),labels=proc.collect_future(),baseline_agents=baseline)
   inputs=present(scenario,a,tokens);save(folder/'inputs.npz',**inputs)
   row.update(status='passed',N=len(tokens),tokens=tokens,cap=cap,timestamp_us=int(scenario.get_time_point(0).time_us),seed_minus_anchor_us=original['seed_timestamp_us']-int(scenario.get_time_point(0).time_us),database_sha256=source['sha256'],files={'inputs.npz':sha(folder/'inputs.npz')},native_source_project=p['models']['SF']['project_root'] if mode=='SF' else project,GT_only_in_labels=True)
  except Exception as exc:row.update(error=type(exc).__name__+': '+str(exc),traceback=traceback.format_exc())
  write(done,row);print('NATIVE',mode,index,sid,row['status'],row.get('N',row.get('error')),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('mode',choices=['SF','WF']);a.add_argument('start',type=int);a.add_argument('end',type=int);a.add_argument('stride',type=int);a.add_argument('offset',type=int);v=a.parse_args();main(v.mode,v.start,v.end,v.stride,v.offset)
