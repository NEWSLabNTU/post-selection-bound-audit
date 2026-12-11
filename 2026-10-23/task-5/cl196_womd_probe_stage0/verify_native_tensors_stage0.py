"""Finish the same fixed 200-window check through native collate_fn torch tensors."""
import json
import pickle
from pathlib import Path
from window_candidates_stage0_v2 import ROOT,UR,Stage0Dataset,get_candidates,OmegaConf,np,torch

sample=json.loads((ROOT/'stage0/crosscheck_200.json').read_text())
assert len(sample)==200 and all(r['match'] for r in sample)
sample_ids={r['scenario_id'] for r in sample}
expected={r['scenario_id']:r for r in (json.loads(s) for s in (ROOT/'stage0/windows.jsonl').read_text().splitlines()) if r['scenario_id'] in sample_ids}
paths={}
for p in sorted((ROOT/'converted').glob('*/raw_identity.jsonl')):
    for line in p.read_text().splitlines():
        row=json.loads(line)
        if row['scenario_id'] in sample_ids: paths[row['scenario_id']]=row['converted_file']
conf=OmegaConf.load(UR/'unitraj/configs/config.yaml')
method=OmegaConf.load(UR/'unitraj/configs/method/autobot.yaml')
conf.method=method
conf=OmegaConf.merge(conf,method)
conf.only_train_on_ego=True
conf.max_num_agents=15
conf.past_len=21
conf.future_len=60
conf.remove_outliers=False
conf.load_data_workers=1
conf.debug=True
dataset=Stage0Dataset(conf,is_validation=True)
dataset.starting_frame=0
details=[]
for item in sample:
    sid=item['scenario_id']
    with open(paths[sid],'rb') as f: scenario=pickle.load(f)
    objects,kept_ids,order,relative,masks=get_candidates(scenario)
    for track in scenario['tracks'].values():
        for state in track['state'].values(): state[21:]=0
    for signal in scenario['dynamic_map_states'].values():
        for key,state in signal['state'].items(): signal['state'][key]=state[:21]
    outputs=dataset.process(dataset.preprocess(scenario))
    native=dataset.collate_fn(outputs)['input_dict']
    ids=[kept_ids[j] for j in dataset.actual_sort[:15]]
    wanted=[expected[sid]['sdc_id']]+[r['track_id'] for r in expected[sid]['context']]
    if ids!=wanted: raise RuntimeError('STOP: collated slot ID mismatch '+sid)
    for key in ['obj_trajs','obj_trajs_mask','map_polylines','map_polylines_mask']:
        assert isinstance(native[key],torch.Tensor) and native[key].device.type=='cpu'
    if not np.allclose(native['obj_trajs'][0,:len(ids),:,:2].numpy(),relative[order[:15],:,:2],rtol=0,atol=1e-5):
        raise RuntimeError('STOP: collated history/current position mismatch '+sid)
    if not np.array_equal(native['obj_trajs_mask'][0,:len(ids)].numpy(),masks[order[:15]]):
        raise RuntimeError('STOP: collated validity mismatch '+sid)
    details.append(dict(scenario_id=sid,match=True,torch_cpu=True,agents_shape=list(native['obj_trajs'].shape),slots=len(ids)))
with (ROOT/'stage0/crosscheck_200_tensors.json').open('x') as f: json.dump(details,f,indent=2)
summary=dict(seed=20261114,checked=len(details),all_match=True,torch_cpu=True,slot_order_and_history_positions_match=True,
             agents_shapes=sorted({tuple(r['agents_shape']) for r in details}),same_sample_as='crosscheck_200.json')
with (ROOT/'stage0/tensor_crosscheck_summary.json').open('x') as f: json.dump(summary,f,indent=2)
print(json.dumps(summary),flush=True)
