nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/mpl
export XDG_CACHE_HOME=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/cache
export TMPDIR=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/tmp
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'DIAG'
import collections,hashlib,json,pathlib,pickle,time
import h5py,numpy as np
R=pathlib.Path('/mnt/evo/thsxw/womd_train')
A=R/'pilot/cache/womd/training-00008';B=R/'cache_v1/training-00008'
started=time.monotonic()
INPUTS={'obj_trajs','obj_trajs_mask','map_polylines','map_polylines_mask','track_index_to_predict'}
TARGETS={'center_gt_trajs','center_gt_trajs_mask','center_gt_final_valid_idx'}
def digest(b):return hashlib.sha256(b).hexdigest()
def eq(x,y):
    if isinstance(x,np.ndarray) or isinstance(y,np.ndarray):
        x,y=np.asarray(x),np.asarray(y);return x.dtype==y.dtype and x.shape==y.shape and x.tobytes()==y.tobytes()
    return x==y
def identity(g):return (np.asarray(g['scenario_id'][()]).tobytes(),np.asarray(g['center_objects_id'][()]).tobytes())
def metrics():return dict(records=0,elements=0,different_elements=0,bitwise_different_elements=0,shape_or_dtype_mismatch_records=0,max_absolute_difference=0.0,max_relative_difference=0.0,zero_reference_nonzero_new=0,nonfinite_mismatch_elements=0,numeric=True)
def update(m,x,y):
    x,y=np.asarray(x),np.asarray(y);m['records']+=1;m['elements']+=x.size
    if x.shape!=y.shape or x.dtype!=y.dtype:m['shape_or_dtype_mismatch_records']+=1;return
    xb=np.frombuffer(x.tobytes(),dtype=np.uint8).reshape(x.size,x.dtype.itemsize)
    yb=np.frombuffer(y.tobytes(),dtype=np.uint8).reshape(y.size,y.dtype.itemsize)
    m['bitwise_different_elements']+=int(np.any(xb!=yb,axis=1).sum())
    if x.dtype.kind not in 'biufc':
        m['numeric']=False;m['different_elements']+=int(np.count_nonzero(x!=y));m['max_absolute_difference']=None;m['max_relative_difference']=None;return
    u,v=x.astype(np.float64),y.astype(np.float64)
    same=(u==v)|(np.isnan(u)&np.isnan(v))
    m['different_elements']+=int((~same).sum())
    finite=np.isfinite(u)&np.isfinite(v)
    m['nonfinite_mismatch_elements']+=int((~same & ~finite).sum())
    if np.any(finite):
        delta=np.abs(v[finite]-u[finite]);ref=np.abs(u[finite])
        m['max_absolute_difference']=max(m['max_absolute_difference'],float(delta.max(initial=0)))
        zero=(ref==0)&(delta!=0);m['zero_reference_nonzero_new']+=int(zero.sum())
        nz=ref!=0
        if np.any(nz):m['max_relative_difference']=max(m['max_relative_difference'],float((delta[nz]/ref[nz]).max(initial=0)))
    if m['nonfinite_mismatch_elements']:m['max_absolute_difference']=float('inf')
def finish(m):
    if m['numeric'] and (m['zero_reference_nonzero_new'] or m['nonfinite_mismatch_elements']):m['max_relative_difference']='Infinity'
    for k in ['max_absolute_difference','max_relative_difference']:
        if isinstance(m[k],float) and not np.isfinite(m[k]):m[k]='Infinity'
    return m

sa=pickle.loads((R/'pilot/converted/00008/dataset_summary.pkl').read_bytes())
sb=pickle.loads((R/'converted_v1/00008/dataset_summary.pkl').read_bytes())
scene_result=dict(pilot_count=len(sa),new_count=len(sb),filename_sets_match=set(sa)==set(sb),byte_identical_scenes=0,byte_different_scenes=0,total_scene_bytes_pilot=0,total_scene_bytes_new=0,changed_fields={})
hash_rows=[]
field_diffs=collections.Counter()
def walk_diff(x,y,path=''):
    if type(x)!=type(y):field_diffs[path+' [type]']+=1;return
    if isinstance(x,dict):
        if set(x)!=set(y):field_diffs[path+' [keys]']+=1
        for k in set(x)&set(y):
            mask=path in ['/tracks','/map_features','/dynamic_map_states','/metadata/object_summary','/metadata/tracks_to_predict']
            walk_diff(x[k],y[k],path+'/'+('*' if mask else str(k)))
    elif isinstance(x,(list,tuple)):
        if len(x)!=len(y):field_diffs[path+' [length]']+=1
        for u,v in zip(x,y):walk_diff(u,v,path+'/*')
    elif not eq(x,y):field_diffs[path]+=1
assert scene_result['filename_sets_match']
for name in sorted(sa):
    a=(R/'pilot/converted/00008'/name).read_bytes();b=(R/'converted_v1/00008'/name).read_bytes()
    scene_result['total_scene_bytes_pilot']+=len(a);scene_result['total_scene_bytes_new']+=len(b)
    identical=a==b;scene_result['byte_identical_scenes']+=int(identical);scene_result['byte_different_scenes']+=int(not identical)
    hash_rows.append((name,digest(a),digest(b)))
    if not identical:walk_diff(pickle.loads(a),pickle.loads(b))
scene_result['changed_fields']=dict(field_diffs)
scene_result['per_scene_hash_checklist_sha256']=digest(json.dumps(hash_rows,separators=(',',':')).encode())
scene_result['auxiliary_files']={}
for name in ['dataset_summary.pkl','dataset_mapping.pkl']:
    a=(R/'pilot/converted/00008'/name).read_bytes();b=(R/'converted_v1/00008'/name).read_bytes()
    scene_result['auxiliary_files'][name]=dict(pilot_sha256=digest(a),new_sha256=digest(b),byte_equal=a==b)

fa=pickle.loads((A/'file_list.pkl').read_bytes());fb=pickle.loads((B/'file_list.pkl').read_bytes())
direct=collections.defaultdict(metrics);aligned=collections.defaultdict(metrics)
fl_metrics=collections.defaultdict(metrics);fl_aligned=collections.defaultdict(metrics)
with h5py.File(A/'0.h5','r') as a,h5py.File(B/'0.h5','r') as b:
    ia={identity(a[k]):k for k in a};ib={identity(b[k]):k for k in b}
    assert len(ia)==len(a) and len(ib)==len(b)
    assert set(ia)==set(ib) and set(a)==set(b)==set(fa)==set(fb)
    order_a=list(fa);order_b=list(fb)
    semantic_a=[identity(a[k]) for k in order_a];semantic_b=[identity(b[k]) for k in order_b]
    membership=dict(pilot_samples=len(a),new_samples=len(b),semantic_membership_equal=set(ia)==set(ib),semantic_identity_duplicates_pilot=len(a)-len(ia),semantic_identity_duplicates_new=len(b)-len(ib),record_key_membership_equal=set(a)==set(b),file_list_record_key_order_equal=order_a==order_b,h5_default_iteration_key_order_equal=list(a)==list(b),writer_semantic_order_equal=semantic_a==semantic_b,writer_semantic_order_differing_positions=sum(x!=y for x,y in zip(semantic_a,semantic_b)))
    manifest_a=[json.loads(x) for x in (R/'pilot/sample_identity_manifest.jsonl').read_text().splitlines()]
    manifest_b=[json.loads(x) for x in (R/'cl208_logs/shards/00008/sample_identity_manifest.jsonl').read_text().splitlines()]
    reader_a=[row['record_key'] for row in manifest_a];reader_b=[row['record_key'] for row in manifest_b]
    membership.update(rev11_record_key_order_equal=reader_a==reader_b,rev11_semantic_order_equal=[identity(a[k]) for k in reader_a]==[identity(b[k]) for k in reader_b],rev11_semantic_order_differing_positions=sum(identity(a[x])!=identity(b[y]) for x,y in zip(reader_a,reader_b)))
    # Only replace the two output-root prefixes; do not permute records or arrays.
    path_changes=0
    for k in fa:
        assert fa[k]['h5_path'].startswith(str(A)+'/') and fb[k]['h5_path'].startswith(str(B)+'/')
        fa[k]['h5_path']=fa[k]['h5_path'].replace(str(A),'<H5_ROOT>',1)
        fb[k]['h5_path']=fb[k]['h5_path'].replace(str(B),'<H5_ROOT>',1)
        path_changes+=1
    normalized_a=pickle.dumps(fa,protocol=pickle.HIGHEST_PROTOCOL);normalized_b=pickle.dumps(fb,protocol=pickle.HIGHEST_PROTOCOL)
    normalized=dict(entries=len(fa),normalized_path_entries=path_changes,record_key_order_equal=list(fa)==list(fb),normalized_serialized_sha256_pilot=digest(normalized_a),normalized_serialized_sha256_new=digest(normalized_b),normalized_serialized_bytes_equal=normalized_a==normalized_b,records_with_non_path_differences=0)
    for ka in order_a:
        kb=ib[identity(a[ka])]
        assert set(a[ka])==set(b[ka])==set(b[kb])
        for field in a[ka]:
            x=a[ka][field][()]
            update(direct[field],x,b[ka][field][()]);update(aligned[field],x,b[kb][field][()])
        rowdiff=False
        for field in fa[ka]:
            if field=='h5_path':assert fa[ka][field]==fb[ka][field];continue
            update(fl_metrics[field],fa[ka][field],fb[ka][field]);rowdiff|=not eq(fa[ka][field],fb[ka][field])
        normalized['records_with_non_path_differences']+=int(rowdiff)
        # Extra diagnostic only: additionally align semantic targets and the
        # per-scene target axis of repeated kalman_difficulty matrices.
        prefix=ka.rsplit('-',1)[0]
        count=fa[ka]['kalman_difficulty'].shape[0]
        permutation=[int(ib[identity(a[prefix+'-'+str(i)])].rsplit('-',1)[1]) for i in range(count)]
        update(fl_aligned['kalman_difficulty'],fa[ka]['kalman_difficulty'],fb[kb]['kalman_difficulty'][permutation])

fields={}
for field in sorted(direct):
    category='model_input' if field in INPUTS else 'loss_target' if field in TARGETS else 'auxiliary_metadata_or_context'
    fields[field]=dict(category=category,same_record_key=finish(direct[field]),semantic_identity_aligned=finish(aligned[field]))
normalized['remaining_field_metrics']={k:finish(v) for k,v in fl_metrics.items()}
normalized['extra_semantic_and_target_axis_alignment_diagnostic']={k:finish(v) for k,v in fl_aligned.items()}
result=dict(scene_file_comparison=scene_result,h5_membership_and_order=membership,h5_fields=fields,file_list_prefix_normalization=normalized,metric_definition=dict(reference='CL206 pilot',absolute='abs(new - pilot)',relative='abs(new - pilot) / abs(pilot); 0/0 -> 0, nonzero/0 -> Infinity',different_elements='numeric inequality; NaN vs NaN treated equal; exact element-byte differences reported separately',bitwise='per-element raw bytes, including signed-zero and NaN payload',non_numeric='count unequal elements; absolute/relative differences not applicable',model_input_source='bound autobot.py forward lines 354-366; loss targets lines 380-383'),elapsed_seconds=time.monotonic()-started)
print('DETAILED_DIAGNOSTIC_JSON',json.dumps(result,allow_nan=False),flush=True)

DIAG
/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -B - <<'BLAS'
import contextlib,hashlib,importlib,io,json,os,pathlib,sys
import numpy as np
result=dict(executable=sys.executable,python=sys.version,numpy_version=np.__version__,numpy_path=np.__file__,environment={k:os.environ.get(k) for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','PYTHONHASHSEED']},scope='current read-only import probe under recorded run settings; not historical per-process telemetry')
try:
    import threadpoolctl
    result['numpy_loaded_threadpools']=threadpoolctl.threadpool_info()
except ImportError as exc:result['threadpoolctl_error']=str(exc)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):np.__config__.show()
result['numpy_build_config']=buf.getvalue()
try:
    import scipy.linalg
    if 'threadpoolctl' in sys.modules:result['after_scipy_threadpools']=threadpoolctl.threadpool_info()
except ImportError as exc:result['scipy_import_error']=str(exc)
print('BLAS_PROBE_JSON',json.dumps(result),flush=True)

BLAS
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'BLAS'
import contextlib,hashlib,importlib,io,json,os,pathlib,sys
import numpy as np
result=dict(executable=sys.executable,python=sys.version,numpy_version=np.__version__,numpy_path=np.__file__,environment={k:os.environ.get(k) for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','PYTHONHASHSEED']},scope='current read-only import probe under recorded run settings; not historical per-process telemetry')
try:
    import threadpoolctl
    result['numpy_loaded_threadpools']=threadpoolctl.threadpool_info()
except ImportError as exc:result['threadpoolctl_error']=str(exc)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):np.__config__.show()
result['numpy_build_config']=buf.getvalue()
try:
    import scipy.linalg
    if 'threadpoolctl' in sys.modules:result['after_scipy_threadpools']=threadpoolctl.threadpool_info()
except ImportError as exc:result['scipy_import_error']=str(exc)
print('BLAS_PROBE_JSON',json.dumps(result),flush=True)

BLAS
date -Iseconds
df -B1 /mnt/evo
