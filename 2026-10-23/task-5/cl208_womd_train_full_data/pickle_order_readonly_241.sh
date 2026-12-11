nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/mpl
export XDG_CACHE_HOME=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/cache
export TMPDIR=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/tmp
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import collections,hashlib,json,pathlib,pickle
import h5py,numpy as np
R=pathlib.Path('/mnt/evo/thsxw/womd_train');A=R/'pilot/cache/womd/training-00008';B=R/'cache_v1/training-00008'
summary=pickle.loads((R/'pilot/converted/00008/dataset_summary.pkl').read_bytes())
changed_order=collections.Counter();scenes_by_field=collections.Counter();different=0;only_order=0
def inspect(x,y,path,fields):
    if isinstance(x,dict) and isinstance(y,dict):
        if list(x)!=list(y):changed_order[path]+=1;fields.add(path)
        for k in x:
            masked=path in ['/tracks','/map_features','/dynamic_map_states','/metadata/object_summary','/metadata/tracks_to_predict']
            inspect(x[k],y[k],path+'/'+('*' if masked else str(k)),fields)
    elif isinstance(x,(list,tuple)) and isinstance(y,(list,tuple)):
        for u,v in zip(x,y):inspect(u,v,path+'/*',fields)
def canonical(x):
    if isinstance(x,dict):return {k:canonical(x[k]) for k in sorted(x,key=lambda k:(type(k).__name__,str(k)))}
    if isinstance(x,list):return [canonical(v) for v in x]
    if isinstance(x,tuple):return tuple(canonical(v) for v in x)
    if isinstance(x,np.ndarray):return x.copy(order='C')
    return x
for name in summary:
    a=(R/'pilot/converted/00008'/name).read_bytes();b=(R/'converted_v1/00008'/name).read_bytes()
    if a==b:continue
    different+=1;x,y=pickle.loads(a),pickle.loads(b);fields=set();inspect(x,y,'',fields)
    scenes_by_field.update(fields)
    only_order+=int(pickle.dumps(canonical(x),protocol=5)==pickle.dumps(canonical(y),protocol=5))
result=dict(byte_different_scenes=different,dictionary_order_different_instances_by_field=dict(changed_order),scenes_with_dictionary_order_difference_by_field=dict(scenes_by_field),different_scenes_equal_after_in_memory_canonical_dict_order=only_order,artifact_files_modified=False)
metrics={}
with h5py.File(A/'0.h5','r') as a,h5py.File(B/'0.h5','r') as b:
    for field in ['center_objects_id','kalman_difficulty']:
        m=dict(records=0,elements=0,different_elements=0,bitwise_different_elements=0,shape_or_dtype_mismatch_records=0,shape_mismatch_records=0,dtype_mismatch_records=0,max_absolute_difference=0.0,max_relative_difference=0.0,zero_reference_nonzero_new=0,nonfinite_mismatch_elements=0,numeric=field=='kalman_difficulty')
        for k in a:
            x,y=np.asarray(a[k][field][()]),np.asarray(b[k][field][()]);m['records']+=1;m['elements']+=x.size
            dtype_diff=x.dtype!=y.dtype;shape_diff=x.shape!=y.shape
            m['shape_or_dtype_mismatch_records']+=int(dtype_diff or shape_diff);m['dtype_mismatch_records']+=int(dtype_diff);m['shape_mismatch_records']+=int(shape_diff)
            assert not shape_diff
            if dtype_diff:m['bitwise_different_elements']+=x.size
            else:m['bitwise_different_elements']+=int(np.any(np.frombuffer(x.tobytes(),dtype=np.uint8).reshape(x.size,x.dtype.itemsize)!=np.frombuffer(y.tobytes(),dtype=np.uint8).reshape(y.size,y.dtype.itemsize),axis=1).sum())
            if not m['numeric']:
                m['different_elements']+=int(np.count_nonzero(x!=y));continue
            u,v=x.astype(np.float64),y.astype(np.float64);same=(u==v)|(np.isnan(u)&np.isnan(v));m['different_elements']+=int((~same).sum())
            assert np.isfinite(u).all() and np.isfinite(v).all()
            delta=np.abs(v-u);ref=np.abs(u);m['max_absolute_difference']=max(m['max_absolute_difference'],float(delta.max(initial=0)))
            m['zero_reference_nonzero_new']+=int(((ref==0)&(delta!=0)).sum());nz=ref!=0
            if np.any(nz):m['max_relative_difference']=max(m['max_relative_difference'],float((delta[nz]/ref[nz]).max(initial=0)))
        if not m['numeric']:m['max_absolute_difference']=m['max_relative_difference']=None
        elif m['zero_reference_nonzero_new']:m['max_relative_difference']='Infinity'
        metrics[field]=m
result['corrected_same_record_key_metrics']=metrics
source=pathlib.Path('/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet/converter/waymo/utils.py')
lines=source.read_text().splitlines();snippets=[]
for i,line in enumerate(lines):
    if 'tracks_to_predict' in line:
        snippets.append([dict(line=j+1,text=lines[j]) for j in range(max(0,i-5),min(len(lines),i+12))])
result['converter_source']=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),tracks_to_predict_context=snippets)
print('PICKLE_ORDER_JSON',json.dumps(result),flush=True)

PY
/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -B - <<'PY'
import hashlib,importlib.util,json,os,pathlib,sys
import numpy as np
p=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/threadpoolctl.py')
spec=importlib.util.spec_from_file_location('readonly_threadpoolctl',str(p));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
result=dict(executable=sys.executable,numpy_version=np.__version__,environment={k:os.environ.get(k) for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS']},numpy_loaded_threadpools=m.threadpool_info(),inspector_path=str(p),inspector_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),inspector_note='Read-only load of pure-Python introspection module; no installation, no sys.path change, no preprocessing rerun',scope='current import probe under the same recorded thread settings; historical threadpool telemetry was not captured')
print('PY39_BLAS_JSON',json.dumps(result),flush=True)

PY
date -Iseconds
df -B1 /mnt/evo
