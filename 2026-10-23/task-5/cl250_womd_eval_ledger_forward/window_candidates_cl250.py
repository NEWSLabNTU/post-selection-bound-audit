"""Stage-0 windows/candidates, plus 200 actual UniTraj dataset-input checks.

No model imports, no postprocess difficulty, and no future coordinate analysis.
Run with the already existing UniTraj Python, read-only, CPU only.
"""
import atexit
import collections
import datetime
import copy
import hashlib
import importlib
import importlib.util
import json
import os
import pickle
import sys
import types
from pathlib import Path

os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['PYTHONDONTWRITEBYTECODE']='1'
ROOT=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
UR=Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
sys.path.insert(0,str(UR))
# CL133's established read-only source path supplies MetaDrive to this runtime.
sys.path.insert(0,'/home/thsxw/cl133/src/MetaDrive')
# Load only the pure-Python, commit-verified ScenarioNet package from plan 2.
# Do not add its site-packages directory or substitute NumPy/compiled libraries.
sn=Path('/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet')
assert hashlib.sha256((sn/'common_utils.py').read_bytes()).hexdigest()=='e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5'
spec=importlib.util.spec_from_file_location('scenarionet',sn/'__init__.py',submodule_search_locations=[str(sn)])
module=importlib.util.module_from_spec(spec)
sys.modules['scenarionet']=module
spec.loader.exec_module(module)
# Import the real AutoBot dataset without eagerly importing unrelated dataset classes.
package=types.ModuleType('unitraj.datasets')
package.__path__=[str(UR/'unitraj/datasets')]
sys.modules['unitraj.datasets']=package
import numpy as np
import torch
from omegaconf import OmegaConf
from unitraj.datasets.autobot_dataset import AutoBotDataset

assert hashlib.sha256((UR/'unitraj/datasets/base_dataset.py').read_bytes()).hexdigest()=='c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
torch.set_num_threads(1)

class Stage0Dataset(AutoBotDataset):
    def load_data(self):
        pass  # no cache construction / dataset.postprocess execution
    def postprocess(self, output):
        raise RuntimeError('Stage0 must never invoke future-derived difficulty/type postprocessing')
    def get_agent_data(self,*args,**kwargs):
        original=np.argsort
        observed=[]
        def capture(a,*sort_args,**sort_kwargs):
            result=original(a,*sort_args,**sort_kwargs)
            observed.append(result.copy())
            return result
        np.argsort=capture
        try:
            output=super().get_agent_data(*args,**kwargs)
        finally:
            np.argsort=original
        assert len(observed)==1
        self.actual_sort=observed[0][0]
        return output

def get_candidates(scenario):
    ids=list(scenario['tracks'])
    sdc_id=scenario['metadata']['sdc_id']
    ego=scenario['tracks'][sdc_id]['state']
    origin=ego['position'][20].astype(np.float32)
    angle=-np.float32(np.asarray(ego['heading'][20]).item())
    cosine,sine=np.cos(angle),np.sin(angle)
    rotation=np.array([[cosine,sine],[-sine,cosine]],dtype=np.float32)
    # Same numerical dtype/order as native preprocessing, independently constructed.
    histories=np.stack([scenario['tracks'][i]['state']['position'][:21].astype(np.float32) for i in ids])
    masks=np.stack([np.asarray(scenario['tracks'][i]['state']['valid'][:21]).reshape(21).astype(bool) for i in ids])
    relative=histories-origin
    relative[...,:2]=np.matmul(relative[...,:2],rotation)
    relative[~masks]=0
    keep=masks.any(axis=1)
    kept_ids=[i for i,yes in zip(ids,keep) if yes]
    relative=relative[keep]
    masks=masks[keep]
    distance=np.linalg.norm(relative[:,-1,:2].astype(np.float64),axis=-1)
    distance[~masks[:,-1]]=1e10
    order=np.argsort(distance)
    ordered_ids=[kept_ids[i] for i in order]
    if ordered_ids[0]!=sdc_id:
        raise RuntimeError('STOP: native distance sort does not put SDC in slot 0')
    objects=[]
    for rank,index in enumerate(order[1:],1):
        track_id=kept_ids[index]
        current=bool(masks[index,-1])
        objects.append(dict(track_id=track_id,object_type=scenario['tracks'][track_id]['type'],
            rank=rank,current_valid=current,current_distance=float(distance[index]) if current else None,
            sorting_distance=float(distance[index]),history_valid_frames=int(masks[index].sum())))
    return objects,kept_ids,order,relative,masks

_deserialized_scenarios = 0


def record_input_access(file_set):
    def append(kind, **counts):
        row = dict(kind=kind, time=datetime.datetime.now().astimezone().isoformat(),
                   pid=os.getpid(), file_set=file_set,
                   purpose='生成输入；反序列化后立即清除未来帧', **counts)
        with (ROOT/'INPUT_PROCESS_ACCESS.jsonl').open('a', encoding='utf-8') as log:
            log.write(json.dumps(row, ensure_ascii=False)+'\n')
            log.flush()
            os.fsync(log.fileno())

    append('start')
    atexit.register(lambda: append('end', deserialized_scenarios=_deserialized_scenarios))


def load_scene(path):
    global _deserialized_scenarios
    with open(path, 'rb') as stream:
        scenario = pickle.load(stream)
        _deserialized_scenarios += 1
        for track in scenario['tracks'].values():
            for state in track['state'].values():
                state[21:] = 0
        for signal in scenario['dynamic_map_states'].values():
            for key, state in signal['state'].items():
                signal['state'][key] = state[:21]
        timestamps = scenario['metadata']['ts']
        timestamps[21:] = [0] * max(0, len(timestamps) - 21)
    return scenario


def main():
    record_input_access(str(ROOT/'converted/*/raw_identity.jsonl') + ' referenced converted_file (superset)')
    out=ROOT/'stage0'
    out.mkdir(exist_ok=False)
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
    identities=[]
    exclusions=collections.Counter()
    timestamps=collections.Counter()
    seen=set()
    for path in sorted((ROOT/'converted').glob('*/raw_identity.jsonl')):
        for line in path.read_text().splitlines():
            row=json.loads(line)
            timestamps[str(row['timestamps'])]+=1
            if row['scenario_id'] in seen:
                raise RuntimeError('STOP: duplicate scenario ID across fixed shards')
            seen.add(row['scenario_id'])
            if not row['sdc_current_valid']: exclusions['sdc_invalid_frame20']+=1;continue
            if row['sdc_type']!=1: raise RuntimeError('STOP: SDC type is not VEHICLE; cannot assume native type configuration')
            identities.append(row)
    assert len(identities)>=200
    sample=set(np.random.RandomState(20261114).choice(len(identities),200,replace=False).tolist())
    trunc={14:collections.Counter(),31:collections.Counter()}
    n_hist=collections.Counter()
    checked=[]
    with (out/'windows.jsonl').open('x') as windows:
        for index,identity in enumerate(identities):
            scenario=load_scene(identity['converted_file'])
            assert scenario['metadata']['sdc_id']==identity['sdc_id']
            assert list(scenario['tracks'])==identity['track_ids']
            objects,kept_ids,order,relative,masks=get_candidates(scenario)
            n=len(objects)
            n_hist[n]+=1
            for k in trunc: trunc[k][max(n-k,0)]+=1
            row=dict(scenario_id=identity['scenario_id'],superset_index=index,sdc_id=identity['sdc_id'],N=n,
                context_occupancy=min(n,14),L=max(n-14,0),context=objects[:14],outside=objects[14:])
            windows.write(json.dumps(row)+'\n')
            if index in sample:
                internal=dataset.preprocess(scenario)
                outputs=dataset.process(internal)
                assert len(outputs)==1
                output=outputs[0]
                actual_ids=[kept_ids[j] for j in dataset.actual_sort[:15]]
                expected_ids=[kept_ids[j] for j in order[:15]]
                if actual_ids!=expected_ids:
                    raise RuntimeError('STOP: crosscheck slot ID order mismatch '+identity['scenario_id'])
                count=len(expected_ids)
                if not np.allclose(output['obj_trajs_pos'][:count],relative[order[:15]],rtol=0,atol=1e-5):
                    raise RuntimeError('STOP: crosscheck slot positions mismatch '+identity['scenario_id'])
                if not np.array_equal(output['obj_trajs_mask'][:count],masks[order[:15]]):
                    raise RuntimeError('STOP: crosscheck historical validity mismatch '+identity['scenario_id'])
                assert str(output['center_objects_id'])==identity['sdc_id']
                assert not output['obj_trajs_mask'][count:].any()
                checked.append(dict(scenario_id=identity['scenario_id'],slots=count,match=True))
    summary=dict(converted_scenarios=len(seen),valid_windows=len(identities),exclusions=dict(exclusions),
        timestamp_counts=dict(timestamps),candidate_N_distribution=dict(sorted(n_hist.items())),
        truncation={str(k):dict(windows=sum(c.values()),truncated_windows=sum(v for l,v in c.items() if l>0),
                               L_ge_32_windows=sum(v for l,v in c.items() if l>=32),L_distribution=dict(sorted(c.items()))) for k,c in trunc.items()},
        crosscheck=dict(seed=20261114,requested=200,checked=len(checked),all_match=len(checked)==200),
        runtime=dict(python=sys.version,numpy=np.__version__,torch=torch.__version__,
            import_bindings={name:dict(path=sys.modules[name].__file__,sha256=hashlib.sha256(Path(sys.modules[name].__file__).read_bytes()).hexdigest()) for name in ['unitraj.datasets.base_dataset','metadrive.scenario.scenario_description','scenarionet.common_utils']}),
        config=OmegaConf.to_container(conf,resolve=True))
    (out/'crosscheck_200.json').write_text(json.dumps(checked,indent=2))
    (out/'candidate_summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary),flush=True)

if __name__=='__main__': main()
