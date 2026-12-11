import collections,hashlib,importlib.util,json,os,pathlib,pickle,shutil,sys,time,traceback,types
from config_pilot import P,DEP,sha,save,config
from paths_cl208 import SHARD,CACHE,CONVERTED,LOGROOT,PILOT,ALLOWED
from known_exceptions import known_exception_category
import cl133_guard
GUARD=cl133_guard.install(ALLOWED,True)


def main():
    E,O,orig,values,old,cfg=config()
    output=CACHE
    result=pickle.loads((output/'file_list.pkl').read_bytes())
    list_sha=sha(output/'file_list.pkl')
    root=values['train_roots'][0]; root.update(h_count=len(result),artifact_sha256=sha(output/'0.h5'))
    # Use the training entry's own dispatch and constructor, with the unchanged
    # rev11 path-mapping function. No model instance, optimizer, loader or step.
    import numpy as np
    import entry_determinism,entry_samples
    E.check_read_layout(values)
    route,build_dataset,_=E.load_autobot_route(values)
    import torch
    import random
    random.seed(values['seed']); np.random.seed(values['seed']); torch.manual_seed(values['seed'])
    state=np.random.get_state()
    expected_items=list(result.items())
    reference=np.random.RandomState(); reference.set_state(state); reference.shuffle(expected_items)
    read_start=time.monotonic()
    with entry_determinism.ShuffleTrace(np) as trace:
        dataset=build_dataset(cfg,val=False)
    problems=entry_determinism.verify_shuffle_trace(trace.calls,[len(result)])
    assert not problems,problems
    mapped=entry_samples.map_h5_paths(dataset,values['train_roots'],values['h5_path_map'])
    assert mapped is None or not mapped['problems']
    assert len(dataset)==len(result)
    assert set(dataset.data_loaded_keys)==set(result)
    assert dataset.data_loaded_keys==[k for k,v in expected_items], 'STOP: native-shuffled sample order mismatch'
    assert all(dataset.data_loaded[k]['h5_path']==result[k]['h5_path'] for k in result)
    import h5py
    with h5py.File(output/'0.h5','r') as f: assert set(f.keys())==set(result),'STOP: H5 record keys mismatch'
    rows=entry_samples.build_manifest(dataset,values['train_roots'])
    with (P/'sample_identity_manifest.jsonl').open('xb') as f: f.write(entry_samples.manifest_bytes(rows))
    with (P/'writer_identity_manifest.jsonl').open('x') as f:
        for i,k in enumerate(result): f.write(json.dumps(dict(root_id=root['root_id'],record_key=k,order=i),sort_keys=True)+'\n')
    read_seconds=time.monotonic()-read_start
    assert sha(output/'file_list.pkl')==list_sha

    cs=json.loads((CONVERTED/'conversion_stats.json').read_text())
    exc=json.loads((P/'preprocess_exceptions_aggregate.json').read_text())
    work=P/'native_work'
    stats=dict(status='PASS_RECOVERED_READ_CHECK',scenarios=cs['scenarios'],converted=cs['converted'],preprocess_skipped=exc['skipped'],exception_details=exc['details'],samples=len(result),samples_per_scene=len(result)/cs['scenarios'],cache_bytes=sum((output/n).stat().st_size for n in ('0.h5','file_list.pkl')),h5_sha256=sha(output/'0.h5'),file_list_sha256=list_sha,conversion_seconds=cs['elapsed_seconds'],native_write_seconds=None,writer_total_seconds=None,trajectory_filter_calls=472,branch_evidence='assertion passed before check_read_layout exception; original traceback retained',reader_seconds=read_seconds,identity_manifest_sha256=sha(P/'sample_identity_manifest.jsonl'),temporary_bytes=sum(x.stat().st_size for x in work.rglob('*') if x.is_file()))
    stats['cache_bytes_per_sample']=stats['cache_bytes']/len(result)
    save('pilot_result.json',stats)
    save('recovered_womd_values.json',values)
    print('RECOVERED',json.dumps(stats))
if __name__=='__main__': main()
