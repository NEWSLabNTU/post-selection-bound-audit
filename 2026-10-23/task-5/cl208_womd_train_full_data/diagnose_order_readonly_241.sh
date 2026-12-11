nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/mpl
export XDG_CACHE_HOME=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/cache
export TMPDIR=/mnt/evo/thsxw/womd_train/cl208_logs/shards/00008/runtime/tmp
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import collections,hashlib,json,pathlib,pickle,time
import h5py,numpy as np
R=pathlib.Path('/mnt/evo/thsxw/womd_train')
old=R/'pilot/cache/womd/training-00008';new=R/'cache_v1/training-00008'
started=time.monotonic()
def key(group): return (np.asarray(group['scenario_id'][()]).tobytes(),np.asarray(group['center_objects_id'][()]).tobytes())
result={}
with h5py.File(old/'0.h5','r') as a,h5py.File(new/'0.h5','r') as b:
    ia={};ib={}
    for name in a: assert key(a[name]) not in ia;ia[key(a[name])]=name
    for name in b: assert key(b[name]) not in ib;ib[key(b[name])]=name
    result.update(identity_unique_old=len(ia),identity_unique_new=len(ib),semantic_identity_sets_match=set(ia)==set(ib))
    changed=0;datasets=0;mismatches=collections.Counter()
    if set(ia)==set(ib):
        for ident,name_a in ia.items():
            name_b=ib[ident];changed+=int(name_a!=name_b)
            x,y=a[name_a],b[name_b]
            if set(x)!=set(y):mismatches['FIELD_NAMES']+=1;continue
            for field in x:
                dx,dy=x[field],y[field];datasets+=1
                if dx.shape!=dy.shape or dx.dtype!=dy.dtype or np.asarray(dx[()]).tobytes()!=np.asarray(dy[()]).tobytes():mismatches[field]+=1
    result.update(record_keys_assigned_to_different_semantic_targets=changed,datasets_compared_after_identity_alignment=datasets,mismatches_after_identity_alignment=dict(mismatches))
summary=pickle.loads((R/'converted_v1/00008/dataset_summary.pkl').read_bytes())
old_summary=pickle.loads((R/'pilot/converted/00008/dataset_summary.pkl').read_bytes())
result['converted_metadata']=dict(scenes=len(summary),tracks_to_predict_present=sum(v.get('tracks_to_predict') is not None for v in summary.values()),nonempty_tracks_to_predict=sum(bool(v.get('tracks_to_predict')) for v in summary.values()),object_summary_present=sum('object_summary' in v for v in summary.values()),pilot_tracks_to_predict_present=sum(v.get('tracks_to_predict') is not None for v in old_summary.values()),prediction_key_types=sorted({type(k).__name__ for v in summary.values() for k in (v.get('tracks_to_predict') or {})}))
result['elapsed_seconds']=time.monotonic()-started
print('ORDER_DIAGNOSTIC_JSON',json.dumps(result),flush=True)

PY
df -B1 /mnt/evo
