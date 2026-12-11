#!/usr/bin/env python3
import argparse,copy,json,pathlib,pickle,sys,time,types
import numpy as np
from omegaconf import OmegaConf

def load_real(root):
    sys.path.insert(0,str(root))
    for name,path in [('unitraj',root/'unitraj'),('unitraj.datasets',root/'unitraj'/'datasets')]:
        if name not in sys.modules:
            m=types.ModuleType(name);m.__path__=[str(path)];m.__package__=name;sys.modules[name]=m
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    return AutoBotDataset

ap=argparse.ArgumentParser(); ap.add_argument('--result',type=pathlib.Path,required=True); ap.add_argument('--timestamps',type=pathlib.Path,required=True); ap.add_argument('--vendor',type=pathlib.Path,required=True); ap.add_argument('--config',type=pathlib.Path,required=True); ap.add_argument('--out',type=pathlib.Path,required=True)
a=ap.parse_args(); AutoBot=load_real(a.vendor); from metadrive.scenario import ScenarioDescription as SD
cfg=OmegaConf.create(json.loads(a.config.read_text())); cfg.only_train_on_ego=True; times={x['identity']:x['timestamps_us'] for x in json.loads(a.timestamps.read_text())['rows']}
rows=[]
for r in json.loads(a.result.read_text())['results']:
    if r['slot']!='overlap': continue
    base=pickle.loads(pathlib.Path(r['output']).read_bytes()); pert=copy.deepcopy(base)
    ego=pert['metadata']['sdc_id']; p=np.asarray(pert['tracks'][ego]['state']['position']); p[21:,:2]+=np.array([123.0,-77.0]); pert['tracks'][ego]['state']['position']=p
    # Recompute the approved backward velocity using the scenario's stored 10 Hz times.
    from anchor_backward_velocity_adapter import apply_backward_ego_velocity
    apply_backward_ego_velocity(pert,times[r['identity']])
    def proc(s):
        ds=object.__new__(AutoBot); ds.config=cfg; ds.starting_frame=0; ds.is_validation=False
        s=copy.deepcopy(s); SD.update_summaries(s); x=ds.process(ds.preprocess(s)); return ds.postprocess(x)[0]
    x,y=proc(base),proc(pert)
    hist_fields=['obj_trajs','obj_trajs_mask','obj_trajs_pos','obj_trajs_last_pos']
    diffs={k:float(np.max(np.abs(np.asarray(x[k],dtype=float)-np.asarray(y[k],dtype=float)))) if np.asarray(x[k]).dtype.kind!='b' else int(np.sum(np.asarray(x[k])!=np.asarray(y[k]))) for k in hist_fields}
    center=np.asarray(x['center_objects_world']).reshape(-1)[:2]; mapcenter=np.asarray(x['map_center']).reshape(-1)[:2]; displacement=float(np.linalg.norm(center-mapcenter)); sufficient=bool(displacement+(2**0.5)*float(cfg.map_range)<500.0)
    cfg_multi=OmegaConf.create(json.loads(a.config.read_text())); cfg_multi.only_train_on_ego=False
    ds=object.__new__(AutoBot); ds.config=cfg_multi; ds.starting_frame=0; ds.is_validation=False
    sm=copy.deepcopy(base); SD.update_summaries(sm); mout=ds.process(ds.preprocess(sm)); mout=ds.postprocess(mout) if mout is not None else []
    targets=[]
    for z in mout:
        c=np.asarray(z['center_objects_world']).reshape(-1); mc=np.asarray(z['map_center']).reshape(-1)[:2]; h=float(c[6]); co=np.cos(h);si=np.sin(h); corners=[]
        for lx in (-70.0,130.0):
            for ly in (-100.0,100.0):
                w=c[:2]+np.array([co*lx-si*ly,si*lx+co*ly]); corners.append(float(np.linalg.norm(w-mc)))
        targets.append({'center_id':str(z['center_objects_id']),'center_type':str(z['center_objects_type']),'max_model_crop_corner_to_source_center_m':max(corners),'contained_in_500m_source_crop':max(corners)<500.0})
    rows.append({'identity':r['identity'],'history_diffs':diffs,'center_to_source_crop_center_m':displacement,'square_100m_crop_sufficiently_inside_source_500m_radius':sufficient,'map_tensor_shape':list(np.asarray(x['map_polylines']).shape),'valid_map_points':int(np.asarray(x['map_polylines_mask']).sum()),'vehicle_training_targets':targets})
obj={'schema':'backward-velocity-unitraj-future-perturbation-v0.1','generated_server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'scope':'15 fixed overlap scenes; only_train_on_ego=true; future positions frames 21+ perturbed','config':OmegaConf.to_container(cfg,resolve=True),'rows':rows}
a.out.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
print(json.dumps({'rows':len(rows),'all_history_equal':all(all(v==0 for v in z['history_diffs'].values()) for z in rows),'vehicle_targets':sum(len(z['vehicle_training_targets']) for z in rows),'all_vehicle_target_maps_contained':all(t['contained_in_500m_source_crop'] for z in rows for t in z['vehicle_training_targets'])}))
