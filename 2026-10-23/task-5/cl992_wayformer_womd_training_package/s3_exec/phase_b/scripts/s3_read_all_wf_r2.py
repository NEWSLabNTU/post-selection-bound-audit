import collections,json,hashlib,os,pathlib,random,sys,traceback
os.environ.setdefault('S3_RUN','full'); os.environ.setdefault('S3_SHARD','00008')
from s3_config_wf import config,sha
from s3_paths_wf import WROOT,CODE
import s3_guard
# CL992-S3 phase B, P10 producer (proposed in REPORT_CL992_S3_PHASE_B_PREP_01 section 2; runs only after the reviewer's
# ruling on that section).  Copy of CL211 full_code/final_reader.py (0af9fed0...); the diff is delivered.  The 100 lzf
# roots go through the Wayformer formal entry's own functions in the order build_data calls them: resolve_model_config,
# check_read_layout, load_wayformer_route (route-source and loaded-module checks), the shuffle trace around the dataset
# build with verify_shuffle_trace against each root's written count, map_h5_paths with the null map, build_manifest,
# and check_membership against identity rows read separately from each lzf 0.h5 with h5py.  In place of
# check_read_binding (which needs an accepted root state the reviewer has not given), each root's 0.h5 and
# file_list.pkl digests are written beside its DONE_LZF.json digests.  Writes only its receipt under logs/p10.
# r2 (copy of s3_read_all_wf.py a1dddf0d...; review 8ec47730 section 4 item 2): after the three seeds, numpy is reseeded
# with data_order_seed when it differs from seed, as train_entry.build_data lines 560-561 do; the receipt records seed,
# data_order_seed, shuffle_seed, the numpy state digest before the build, and that P10 says nothing about the order
# within a root.
OUT=WROOT/'logs'/'p10'
SHARD_LIST=CODE/'TRAIN_SHARDS_v1.txt'
SHARD_LIST_SHA='1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4'
GUARD=s3_guard.install([str(OUT)],True)
def main():
    OUT.mkdir(parents=True,exist_ok=False)
    for k,d in (('MPLCONFIGDIR','mpl'),('XDG_CACHE_HOME','cache'),('TMPDIR','tmp'),('TORCH_HOME','torch')):  # as CL211 run_shard.sh, inside the receipt dir
        (OUT/'runtime'/d).mkdir(parents=True); os.environ[k]=str(OUT/'runtime'/d)
    import tempfile; tempfile.tempdir=os.environ['TMPDIR']
    assert sha(SHARD_LIST)==SHARD_LIST_SHA,'STOP: shard list digest'
    shards=[l.strip() for l in SHARD_LIST.read_text().splitlines() if l.strip() and not l.startswith('#')]
    assert len(shards)==100 and len(set(shards))==100
    E,O,orig,values,old,cfg=config()
    written,roots,digests={},[],{}
    for s in shards:
        st=json.loads((WROOT/'logs'/'full'/s/'pilot_result.json').read_text()); assert st['status']=='PASS',s
        z=WROOT/'cache_lzf'/('training-'+s); dz=json.loads((z/'DONE_LZF.json').read_text())
        h5,fl=sha(z/'0.h5'),sha(z/'file_list.pkl')
        digests[str(z)]=dict(h5_sha256=h5,file_list_sha256=fl,done_lzf_h5=dz['h5_sha256'],done_lzf_file_list=dz['file_list_sha256'],equal=(h5==dz['h5_sha256'] and fl==dz['file_list_sha256']))
        written[str(z)]=st['samples']
        roots.append(dict(root_id='training-'+s,h5_dir=str(z),train_data_path=str(WROOT/'converted'/('training-'+s)/'cache_lzf'),max_data_num=1000000000,starting_frame=0,h_count=st['samples'],artifact_sha256=h5))
    values['train_roots']=roots; values['cache_path']=str(WROOT); values['h5_path_map']=None
    rt=type('Runtime',(),{'OmegaConf':O})
    cfg=E.resolve_model_config(rt,values)
    E.check_read_layout(values)
    route,build,_=E.load_wayformer_route(values)
    import numpy as np,torch,h5py,entry_determinism,entry_samples
    random.seed(values['seed']);np.random.seed(values['seed']);torch.manual_seed(values['seed'])
    if values['data_order_seed']!=values['seed']:np.random.seed(values['data_order_seed'])  # train_entry.build_data lines 560-561
    shuffle_seed=values['data_order_seed'] if values['data_order_seed']!=values['seed'] else values['seed']
    numpy_before=entry_determinism.numpy_state_sha(np)
    with entry_determinism.ShuffleTrace(np) as trace:dataset=build(cfg,val=False)
    shuffle_problems=entry_determinism.verify_shuffle_trace(trace.calls,[r['h_count'] for r in roots])
    mapped=entry_samples.map_h5_paths(dataset,roots,values['h5_path_map'])
    map_problems=[] if mapped is None else mapped['problems']
    paths=[dataset.data_loaded[k]['h5_path'] for k in dataset.data_loaded_keys]
    per_root=collections.Counter(os.path.dirname(p) for p in paths)
    try:
        rows=entry_samples.build_manifest(dataset,roots); manifest_error=None
    except entry_samples.ManifestError as exc:
        rows,manifest_error=[],str(exc)
    frozen=[]
    for r in roots:
        with h5py.File(os.path.join(r['h5_dir'],'0.h5'),'r') as f:
            frozen.extend(dict(root_id=r['root_id'],artifact_sha256=r['artifact_sha256'],h5_name='0.h5',record_key=k) for k in f.keys())
    membership_problems=([manifest_error] if manifest_error else [])+entry_samples.check_membership(rows,frozen,roots)
    p=OUT/'p10_sample_identity_manifest.jsonl'
    with p.open('xb') as f:f.write(entry_samples.manifest_bytes(rows))
    diffs=[dict(key=k,before=orig.get(k),after=v) for k,v in values.items() if orig.get(k)!=v]
    receipt=dict(status='PASS' if not (shuffle_problems or map_problems or membership_problems) and all(d['equal'] for d in digests.values()) else 'FAIL',
                 roots_in_order=[r['h5_dir'] for r in roots],per_root={k:per_root.get(k,0) for k in written},total_read=len(dataset),
                 h5_paths_seen=sorted(set(paths)),membership_problems=membership_problems[:50],shuffle_problems=shuffle_problems,map_problems=map_problems,
                 root_digests=digests,identity_manifest_sha256=sha(p),configuration_differences=[d['key'] for d in diffs],shuffle_trace=trace.calls,
                 route_loaded=route.get('loaded'),guard_events=GUARD,
                 seed=values['seed'],data_order_seed=values['data_order_seed'],shuffle_seed=shuffle_seed,numpy_state_before_build=numpy_before,
                 order_note='P10 checks which roots and samples are read and the shuffle call order against the written counts; it says nothing about the order of samples within a root')
    with (OUT/'p10_receipt.json').open('x') as f: json.dump(receipt,f,indent=2)
    with (OUT/'written_counts.json').open('x') as f: json.dump(written,f,indent=2)
    with (OUT/'lzf_roots.txt').open('x') as f: f.write(''.join(r['h5_dir']+'\n' for r in roots))
    print('P10_READER',receipt['status'],len(dataset),sha(p),flush=True)
if __name__=='__main__':
    try: main()
    except BaseException:
        if OUT.is_dir():
            with (OUT/'p10_reader_stop.txt').open('a') as f: f.write(traceback.format_exc())
        raise
