nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import collections,io,json,pathlib,pickle
R=pathlib.Path('/mnt/evo/thsxw/womd_train')
summary=pickle.loads((R/'pilot/converted/00008/dataset_summary.pkl').read_bytes())
class Traced(pickle._Unpickler):
    dispatch=pickle._Unpickler.dispatch.copy()
    def __init__(self,b):super().__init__(io.BytesIO(b));self.set_order={}
    def load_additems(self):
        items=self.pop_mark();target=self.stack[-1]
        self.set_order.setdefault(id(target),[]).extend(items);target.update(items)
    dispatch[pickle.ADDITEMS[0]]=load_additems
    def load_frozenset(self):
        items=self.pop_mark();target=frozenset(items);self.set_order[id(target)]=items;self.append(target)
    dispatch[pickle.FROZENSET[0]]=load_frozenset
def masked(path,k):return '*' if path in ['/tracks','/map_features','/dynamic_map_states','/metadata/object_summary','/metadata/tracks_to_predict'] else str(k)
def paths(x,path='',out=None):
    if out is None:out={}
    if isinstance(x,(set,frozenset)):out[path]=x
    elif isinstance(x,dict):
        for k,v in x.items():paths(v,path+'/'+masked(path,k),out)
    elif isinstance(x,(list,tuple)):
        for v in x:paths(v,path+'/*',out)
    return out
def normalize_sets(x):
    if isinstance(x,(set,frozenset)):return ('SET_CANONICAL',tuple(sorted(x,key=lambda v:(type(v).__name__,str(v)))))
    if isinstance(x,dict):return {k:normalize_sets(v) for k,v in x.items()}
    if isinstance(x,list):return [normalize_sets(v) for v in x]
    if isinstance(x,tuple):return tuple(normalize_sets(v) for v in x)
    return x
fields=collections.Counter();set_fields=collections.Counter();diff_scenes=0;covered=0;normalized_equal=0;unlocated=0
for name in summary:
    ba=(R/'pilot/converted/00008'/name).read_bytes();bb=(R/'converted_v1/00008'/name).read_bytes()
    if ba==bb:continue
    diff_scenes+=1;ua,ub=Traced(ba),Traced(bb);a,b=ua.load(),ub.load();pa,pb=paths(a),paths(b)
    assert set(pa)==set(pb)
    scene_fields=set()
    for path in pa:
        set_fields[path]+=1
        assert pa[path]==pb[path]
        oa,ob=ua.set_order.get(id(pa[path])),ub.set_order.get(id(pb[path]))
        if oa!=ob:fields[path]+=1;scene_fields.add(path)
    covered+=int(bool(scene_fields));unlocated+=int(not scene_fields)
    normalized_equal+=int(pickle.dumps(normalize_sets(a),protocol=5)==pickle.dumps(normalize_sets(b),protocol=5))
print('PICKLE_SET_DIAGNOSTIC_JSON',json.dumps(dict(byte_different_scenes=diff_scenes,sets_present_in_different_scenes=dict(set_fields),serialized_set_member_order_differences_by_field=dict(fields),scenes_with_located_serialized_set_order_difference=covered,scenes_without_located_set_order_difference=unlocated,different_scenes_equal_after_only_in_memory_set_normalization=normalized_equal,set_values_identical=True,artifact_files_modified=False)),flush=True)

PY
date -Iseconds
df -B1 /mnt/evo
