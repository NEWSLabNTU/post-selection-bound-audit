import collections,hashlib,importlib.util,json,os,pathlib,pickle,shutil,sys,time,traceback,types
from s3_config_wf import P,DEP,sha,save,config
from s3_paths_wf import RUN,SHARD,CACHE,CONVERTED,CODE,P4_RECEIPT,ALLOWED,DENY_READ
from known_exceptions import known_exception_category
import s3_guard
GUARD=s3_guard.install(ALLOWED,True,DENY_READ)
# CL992-S3 phase B, P6/P7 producer.  Copy of CL211 full_code/write_native_pilot.py (aac0a3bb...); the diff against the
# original is delivered.  Changes: the 142 paths (s3_paths_wf); P4 receipt in place of raw_verification.json; the code
# files from womd_v1/code (run_full_autobot_h5.py e7f999e0..., writer_bindings_142.json, CL447 wf_native.py cb660212...);
# the Wayformer native path WF.native_write (WayformerDataset, the resolved config passed in) in place of W.native_write
# with W.CONFIG replaced; the CONFIG check runs against WF.make_config(W) (W.CONFIG with the four Wayformer fields) and
# WF.check_yaml; quota against the accepted /tmp3 line; the read part uses E.load_wayformer_route.
LINE=510000000000      # accepted 142 /tmp3 pause line (acceptance 7ff9cd05 section 1)
ROOT_QUOTA=40000000000 # per-root write cap (raw root of one shard), not a reservation

def main():
    started=time.monotonic()
    p4=[l for l in P4_RECEIPT.read_text().splitlines() if l.strip()]
    assert p4 and p4[-1].strip()=='RESULT P4 PASS','STOP: no P4 PASS for this shard'
    converted=CONVERTED
    cs=json.loads((converted/'conversion_stats.json').read_text())
    assert not cs['stop'] and cs['failures']==0,'STOP: conversion failure requires review'
    E,O,orig,values,old,cfg=config()
    assert P.is_dir() and (P/'config_audit.json').is_file(),'STOP: the P5 audit of this run did not pass first'
    full=CODE/'run_full_autobot_h5.py'
    assert sha(full)=='e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f'
    spec=importlib.util.spec_from_file_location('cl76_native_writer',str(full)); F=importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
    ep=json.loads((CODE/'writer_bindings_142.json').read_text())
    W=F.load_writer(ep)
    wfp=CODE/'wf_native.py'
    assert sha(wfp)=='cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db'
    spec=importlib.util.spec_from_file_location('wf_native',str(wfp)); WF=importlib.util.module_from_spec(spec); spec.loader.exec_module(WF)
    resolved=O.to_container(cfg,resolve=True)
    # Keep W's Quota/BoundedFile and BaseDataset.process_data_chunk byte-for-byte; WF.native_write takes the config as an
    # argument, so the bound formal resolution goes in directly (CL211 assigned it to W.CONFIG).
    wfc=WF.make_config(W)
    WF.check_yaml(values['unitraj_root'],wfc)
    operational={'method','starting_frame','load_data_workers','use_cache'}
    for key,val in wfc.items():
        if key not in operational: assert resolved[key]==val,(key,'CL447/Wayformer preprocessing mismatch')
    assert resolved['method']['model_name']=='wayformer'
    save('w_config.json',W.CONFIG); save('wf_config.json',wfc)
    output=pathlib.Path(values['train_roots'][0]['h5_dir'])
    free=shutil.disk_usage('/tmp3').free
    assert free-ROOT_QUOTA>LINE,'PAUSE: /tmp3 free %d minus the root cap would cross the accepted line'%free
    output.mkdir(parents=True,exist_ok=False)
    work=P/'native_work'; (work/'tmp').mkdir(parents=True,exist_ok=False)
    mapping=pickle.loads((converted/'dataset_mapping.pkl').read_bytes())
    summary=pickle.loads((converted/'dataset_summary.pkl').read_bytes())
    names=list(summary)
    assert len(names)==cs['converted'] and set(names)==set(mapping)
    if RUN=='pre': names=names[:1]  # step 4: one scene
    limit=ROOT_QUOTA
    limits=dict(logical_limit_bytes=limit,auxiliary_limit_bytes=limit,h5_limit_bytes=limit,reservation_bytes=limit)
    quota=W.Quota(output,limits)
    exceptions=[]; count=dict(trajectory_filter_calls=0,scene_reads=0,successful_scenes=0,zero_target_scenes=0,sample_records=0)
    base_path=str(pathlib.Path(values['unitraj_root'])/'unitraj/datasets/base_dataset.py')
    def trace_chunk(frame,event,arg):
        if event=='line':
            if frame.f_lineno==124: count['scene_reads']+=1
            if frame.f_lineno==132:
                exc=frame.f_locals['e']
                tb=traceback.extract_tb(exc.__traceback__)
                item=dict(type=type(exc).__name__,message=str(exc),location=[dict(file=x.filename,line=x.lineno,function=x.name) for x in tb])
                exceptions.append(item)
                save_name=P/'preprocess_exceptions_aggregate.json'
                save_name.write_text(json.dumps(dict(skipped=len(exceptions),details=exceptions),indent=2))
                category=known_exception_category(item,values['unitraj_root'])
                if category is None: raise SystemExit('STOP_SHARD: unregistered preprocessing exception')
            if frame.f_lineno==135 and frame.f_locals['output'] is not None:
                result=frame.f_locals['output']; count['successful_scenes']+=1
                count['sample_records']+=len(result); count['zero_target_scenes']+=int(len(result)==0)
        return trace_chunk
    def trace_global(frame,event,arg):
        if frame.f_code.co_filename==base_path and frame.f_code.co_name=='trajectory_filter' and event=='call': count['trajectory_filter_calls']+=1
        if frame.f_code.co_filename==base_path and frame.f_code.co_name=='process_data_chunk': return trace_chunk
        return None
    write_start=time.monotonic()
    sys.settrace(trace_global)
    try: result=WF.native_write(W,resolved,pathlib.Path(values['unitraj_root']),output,work,converted,mapping,names,'womd_training_'+SHARD,quota)
    finally: sys.settrace(None)
    quota.write_new(output/'file_list.pkl',pickle.dumps(result,protocol=pickle.HIGHEST_PROTOCOL))
    write_seconds=time.monotonic()-write_start
    assert count['scene_reads']==len(names)
    assert count['trajectory_filter_calls']==len(names)
    assert count['sample_records']==len(result)
    assert len(result)>0 or RUN=='pre'
    assert all(known_exception_category(x,values['unitraj_root']) is not None for x in exceptions)
    if not result:  # step 4 only: the one scene gave no record; the entry read part is then first exercised at step 5
        save('pilot_result.json',dict(status='PASS_NO_RECORDS',scenarios=cs['scenarios'],converted=cs['converted'],scenes_written=len(names),preprocess_skipped=len(exceptions),exception_details=exceptions,**count,samples=0,native_write_seconds=write_seconds,guard_events=GUARD))
        print('PILOT_PASS_NO_RECORDS',json.dumps(count),flush=True); return
    cache_bytes=sum((output/n).stat().st_size for n in ('0.h5','file_list.pkl'))
    h5_sha=sha(output/'0.h5'); list_sha=sha(output/'file_list.pkl')
    root=values['train_roots'][0]; root.update(h_count=len(result),artifact_sha256=h5_sha)
    assert root['max_data_num']>=len(result)
    # Use the training entry's own dispatch and constructor, with the unchanged path-mapping function. No model
    # instance, optimizer, loader or step.
    import numpy as np
    import entry_determinism,entry_samples
    E.check_read_layout(values)
    route,build_dataset,_=E.load_wayformer_route(values)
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
    stats=dict(status='PASS',scenarios=cs['scenarios'],converted=cs['converted'],preprocess_skipped=len(exceptions),exception_details=exceptions,**count,samples=len(result),samples_per_scene=len(result)/cs['scenarios'],cache_bytes=cache_bytes,h5_bytes=(output/'0.h5').stat().st_size,file_list_bytes=(output/'file_list.pkl').stat().st_size,cache_bytes_per_sample=cache_bytes/len(result),h5_sha256=h5_sha,file_list_sha256=list_sha,conversion_seconds=cs['elapsed_seconds'],native_write_seconds=write_seconds,reader_seconds=read_seconds,writer_total_seconds=time.monotonic()-started,identity_manifest_sha256=sha(P/'sample_identity_manifest.jsonl'),writer_identity_manifest_sha256=sha(P/'writer_identity_manifest.jsonl'),reader_count=len(dataset),identity_membership_match=True,native_shuffle_order_match=True,writer_order_preserved=True,h5_path_map=mapped,h5_path_map_reason='No relocation; native absolute paths already point to the bound root. None branch.',shuffle_trace=trace.calls,route_loaded=route.get('loaded'),gpu_used=False,guard_events=GUARD,free_bytes_after=shutil.disk_usage('/tmp3').free,temporary_bytes=sum(x.stat().st_size for x in work.rglob('*') if x.is_file()))
    save('pilot_result.json',stats)
    save('womd_values_bound_to_cache.json',values)
    print('PILOT_PASS',json.dumps({k:stats[k] for k in ['scenarios','samples','preprocess_skipped','cache_bytes','native_write_seconds']}),flush=True)

if __name__=='__main__':
    try: main()
    except BaseException as exc:
        if P.is_dir(): save('writer_stop.json',dict(status='STOP',type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc(),guard_events=GUARD))
        else: print('WRITER_STOP_BEFORE_LOG_DIR',type(exc).__name__,str(exc),flush=True)
        raise
