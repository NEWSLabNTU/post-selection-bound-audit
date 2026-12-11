#!/usr/bin/env python3
import argparse,copy,hashlib,json,pathlib,pickle,sys,time,types
import numpy as np
from omegaconf import OmegaConf
def load_real(root):
 sys.path.insert(0,str(root))
 for name,path in [('unitraj',root/'unitraj'),('unitraj.datasets',root/'unitraj'/'datasets')]:
  if name not in sys.modules:
   m=types.ModuleType(name);m.__path__=[str(path)];m.__package__=name;sys.modules[name]=m
 from unitraj.datasets.autobot_dataset import AutoBotDataset
 from scenarionet.common_utils import read_dataset_summary,read_scenario
 return AutoBotDataset,read_dataset_summary,read_scenario
def normid(x):return x.decode() if isinstance(x,(bytes,np.bytes_)) else str(x)
def summarize(a,b):
 if a.shape!=b.shape:return {'shape_old':list(a.shape),'shape_new':list(b.shape),'equal':False,'reason':'shape'}
 if a.dtype.kind in 'fci':
  d=np.abs(a.astype(np.float64)-b.astype(np.float64)); mi=np.unravel_index(int(np.nanargmax(d)),d.shape) if d.size else ()
  return {'shape':list(a.shape),'equal_atol_1e-5':bool(np.all(d<=1e-5)),'max_abs':float(np.nanmax(d,initial=0)),'mean_abs':float(np.nanmean(d)) if d.size else 0.0,'max_index':list(map(int,mi)),'count_gt_1e-5':int(np.sum(d>1e-5)),'nan_count':int(np.isnan(d).sum())}
 return {'shape':list(a.shape),'equal':bool(np.array_equal(a,b))}
ap=argparse.ArgumentParser();ap.add_argument('--index',type=pathlib.Path,required=True);ap.add_argument('--old-root',type=pathlib.Path,required=True);ap.add_argument('--new-root',type=pathlib.Path,required=True);ap.add_argument('--vendor',type=pathlib.Path,required=True);ap.add_argument('--config',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);a=ap.parse_args()
AutoBot,summary,read=load_real(a.vendor); from metadrive.scenario import ScenarioDescription as SD
cfg=OmegaConf.create(json.loads(a.config.read_text())); cfg.only_train_on_ego=False; idx=json.loads(a.index.read_text()); rows=[]
for r in idx['rows']:
 olddir=a.old_root/r['recording_id'];_,names,mapping=summary(str(olddir)); old=None; hit=None
 for name in names:
  candidate=read(str(olddir),mapping,name); meta=candidate.get('metadata',{})
  if str(meta.get('scenario_token','')).lower()==r['old_scenario_token'].lower() and str(meta.get('log_name',''))==r['old_log_name']:
   if old is not None:raise RuntimeError(f"duplicate old payload identity {r['recording_id']} {r['old_scenario_token']}")
   old=candidate;hit=name
 if old is None:raise RuntimeError(f"old payload identity not found {r['recording_id']} {r['old_scenario_token']}")
 newp=a.new_root/(r['new_identity']+'.pkl'); new=pickle.loads(newp.read_bytes())
 def proc(s,start):
  ds=object.__new__(AutoBot);ds.config=cfg;ds.starting_frame=int(start);ds.is_validation=False
  s=copy.deepcopy(s);SD.update_summaries(s);internal=ds.preprocess(s);out=ds.process(internal);return ds.postprocess(out) if out is not None else None
 oldout=proc(old,r['old_starting_frame']);newout=proc(new,0)
 oldmap={normid(x['center_objects_id']):x for x in (oldout or [])};newmap={normid(x['center_objects_id']):x for x in (newout or [])};common=sorted(set(oldmap)&set(newmap));cmp=[]
 for k in common:
  x,y=oldmap[k],newmap[k]; cmp.append({'center_id':k,'center_gt_trajs_src':summarize(np.asarray(x['center_gt_trajs_src']),np.asarray(y['center_gt_trajs_src'])),'center_gt_trajs':summarize(np.asarray(x['center_gt_trajs']),np.asarray(y['center_gt_trajs'])),'center_gt_trajs_mask':summarize(np.asarray(x['center_gt_trajs_mask']),np.asarray(y['center_gt_trajs_mask'])),'obj_trajs':summarize(np.asarray(x['obj_trajs']),np.asarray(y['obj_trajs'])),'obj_trajs_mask':summarize(np.asarray(x['obj_trajs_mask']),np.asarray(y['obj_trajs_mask'])),'map_polylines':summarize(np.asarray(x['map_polylines']),np.asarray(y['map_polylines'])),'map_polylines_mask':summarize(np.asarray(x['map_polylines_mask']),np.asarray(y['map_polylines_mask']))})
 rows.append({'recording_id':r['recording_id'],'anchor_timestamp_us':r['anchor_timestamp_us'],'old_starting_frame':r['old_starting_frame'],'old_payload_name':hit,'old_center_ids':sorted(oldmap),'new_center_ids':sorted(newmap),'common_center_ids':common,'old_track_ids':sorted(map(str,old['tracks'].keys())),'new_track_ids':sorted(map(str,new['tracks'].keys())),'comparisons':cmp})
obj={'schema':'unitraj-overlap-summary-contract-test-v0.1','scope':'FINITE_TEST_WITH_FORMAL_SD_UPDATE_SUMMARIES_AND_MULTITARGET_CONFIG','generated_server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'float_rule':'rtol=0, atol=1e-5 fixed before results','config':OmegaConf.to_container(cfg,resolve=True),'rows':rows}
a.out.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n');print(json.dumps({'rows':len(rows),'cases_with_common_centers':sum(bool(r['common_center_ids']) for r in rows),'common_centers':sum(len(r['common_center_ids']) for r in rows)}))
