"""PC only. Original resolve(train), no site, model, tensor, input, or checkpoint.
Compare complete effective configuration overlays against the retained post-build 06 A1.
No attempt to simulate OmegaConf, instantiate the model or dereference its anchor path.
"""
import ast, hashlib, json, sys
from copy import deepcopy
from pathlib import Path

D = Path(__file__).resolve().parent
E = D.parent.parent
T = E.parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = (D/'BASIS.sha256').read_bytes()
assert sha(raw) == 'dc5a6233276841f49b97b96128aa30720c578832225bcb1bf00a76c9793e3910'
pins = [s.split('  ',1) for s in raw.decode().splitlines()]
paths = [T/p for h,p in pins]
def read(i):
    data = paths[i].read_bytes()
    assert sha(data) == pins[i][0], i
    return data

load = lambda i: json.loads(read(i))
original = read(5)
assert original == read(6)
a1 = json.loads(original)
assert a1['seed'] == 20261006
assert load(15)['config_sha256'] == pins[1][0] and pins[1][0] in read(16).decode()
r142 = E/'mtr0708_autoresume_20261212/entry_bound_142'
r118 = E/'entry_r2'
docs = [load(i) for i in range(5)]
for i,doc in enumerate(docs):
    tree = r142 if i<3 else r118
    mapping = doc['fields']['entry_code_sha256']['value']
    for name,h in mapping.items():
        assert name.endswith('.py') and Path(name).name == name
        assert sha((tree/name).read_bytes()) == h, (i,name)
    print('BOUND',i,tree.name,len(mapping))
for name in ('train_entry.py','entry_config.py','entry_env.py','entry_stop.py','entry_determinism.py'):
    assert (r118/name).read_bytes() == (r142/name).read_bytes(), name

def runtime_signature(folder):
    tree = ast.parse((folder/'mtr_runtime.py').read_bytes())
    return {n.name if isinstance(n,ast.FunctionDef) else n.targets[0].id:ast.dump(n)
            for n in tree.body if (isinstance(n,ast.FunctionDef) and n.name=='verify_model_config')
            or (isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
                and n.targets[0].id in ('READ_SETTINGS','SCHEDULE'))}

sig = runtime_signature(r142)
assert len(sig)==3 and sig == runtime_signature(r118)
sys.path.insert(0,str(r118))
import entry_config
assert Path(entry_config.__file__).resolve() == r118/'entry_config.py'
read(9)
read(10)
sys.path[:0] = [str(paths[9].parent),str(paths[10].parent)]
import formal_model_118 as m
assert Path(m.__file__).resolve() == paths[9]
assert '/seed' not in m.DATA_KEYS
anchor = 'c1d3ca46cde28bebfc4c41baf5f2cef699ceb242ccc4fea10bfdfd71633b38fa'
values = []
for i,(doc,seed) in enumerate(zip(docs,[20261006,20261007,20261008,20261006,20261007])):
    options = doc.pop('mtr')
    # PC r2 replaces resolve07.py only for path semantics during resolve().
    # Isolate the two module aliases, never mutate global os or touch remote paths.
    import posixpath
    from unittest.mock import patch
    class PosixPaths:
        path = posixpath
        sep = posixpath.sep
        def __getattr__(self,key):
            return getattr(original_os,key)
    original_os = entry_config.os
    with patch.object(entry_config,'os',PosixPaths()), patch.object(entry_config.entry_stop,'os',PosixPaths()):
        v = entry_config.resolve(doc,'train')
    assert v['seed']==v['data_order_seed']==seed
    assert v['required_process_env']['PYTHONHASHSEED']==str(seed)
    assert v['run_phase']==('formal' if i<3 else 'server_test')
    assert v['seed_policy']==dict(first=20261006,required_followups=[20261007,20261008])
    if i in (1,2):
        assert v['first_seed_lineage_sha256']=='bc7af1276b771c856c202c4546abc36e27ca5f90f862ec7a73897978a61aa50d'
    else:
        assert v.get('first_seed_lineage_sha256') is None
    assert v['upstream_config_yaml']['sha256']==sha(read(11))
    assert v['method_yaml']['sha256']==sha(read(12))
    assert v['bound_source_sha256']['unitraj/models/mtr/MTR.py']=='9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b'
    assert options['anchors']['sha256']==anchor
    v['mtr']=options
    values.append(v)
    print('RESOLVE',seed,v['run_phase'],v['run_identity'],'roots',len(v['train_roots']),
          'anchor_binding',options['anchors']['path'],anchor,'first_lineage',v.get('first_seed_lineage_sha256'))

def projected(v):
    # Same explicit assignments as train_entry.py:203-213, retaining all other
    # post-build A1 fields on the shared YAML and source identities above.
    t = deepcopy(a1)
    for k in ('seed','exp_name','debug','devices','load_num_workers','cache_path','use_cache',
              'train_batch_size','learning_rate'):
        t[k]=v[k]
    t.update(ckpt_path=None,overwrite_cache=False,remove_outliers=False)
    for k in ('train_data_path','max_data_num','starting_frame'):
        t[k]=[r[k] for r in v['train_roots']]
    for k in ('train_batch_size','learning_rate'):
        t['method'][k]=v[k]
    for branch in (t,t['method']):
        branch['MOTION_DECODER']['INTENTION_POINTS_FILE']=v['mtr']['anchors']['path']
    return t

canonical = lambda x: json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
for v in values[:3]:
    assert canonical(projected(v))==canonical(dict(a1,seed=v['seed']))
    print('TRAIN_OVERLAY',v['seed'],'only_seed_delta',v['seed']!=a1['seed'])
ref = original.replace(b'"seed":20261006',b'"seed":20261007')
assert original.count(b'"seed":20261006')==1
assert canonical(json.loads(ref))==canonical(projected(values[1]))
assert m.path_free_diff(a1,json.loads(ref))==[('/seed',20261006,20261007)]
def check(label,base,eval_values,want):
    diff=m.path_free_diff(base,projected(eval_values))
    other=[x[0] for x in diff if x[0] not in m.DATA_KEYS]
    print('PROJECTED_COMPARE',label,'diff',[x[0] for x in diff],'outside_DATA_KEYS',other)
    assert other==want

check('06 original',a1,values[3],[])
check('07 rejected old reference',a1,values[4],['/seed'])
check('07 derived reference',json.loads(ref),values[4],[])
old = load(7)
w6 = load(8)
assert old['a1_eval_config']==w6['a1_eval_config']=='/home/thsxw/mtr_eval_118_20261212/payload/A1_EVAL_CONFIG.json'
assert old['epoch']==40 and old['run_id']=='15404687ffde446a8234d0bc8a30dbfa'
assert old['weights_sha256']=='298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b'
assert old['weights'].endswith('/20261007/epoch=040-b'+old['run_id'][:16]+'.ckpt.replica')
name = 'A1_DERIVED_FROM_06_SEED07.json'
new = dict(old,a1_eval_config=old['a1_eval_config'].replace('A1_EVAL_CONFIG.json',name))
assert [k for k in old if old[k]!=new[k]]==['a1_eval_config']
order = read(13).decode().splitlines()
assert len(order)==7
for line in order:
    job,pin=line.split()
    data=(paths[13].parent/(job+'.json')).read_bytes()
    assert sha(data)==pin
    j=json.loads(data)
    assert j['name']==job and j['purpose']=='check' and j['seed']==20261007
    assert j['lineage']=='/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json'
    assert j['formal_config_sha256']==pins[4][0] and j['checkpoint_sha256']==new['weights_sha256']
assert len(read(14).decode().splitlines())==4
target = D/'replacement'/'payload'
target.mkdir(parents=True)
for key,data in [(name,ref),('WEIGHTS_07_E40.json',(json.dumps(new,sort_keys=True,indent=1)+'\n').encode())]:
    with (target/key).open('xb') as f:
        f.write(data)
    assert (target/key).read_bytes()==data
    print('PC_ONLY',key,sha(data))
print('7 job pins retained. No model build, anchor contents, live stack or signed run verified.')
