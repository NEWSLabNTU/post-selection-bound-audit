from pathlib import Path
import json, ast, sys, hashlib, copy
E=Path(__file__).resolve().parents[1]/'cl829_mtr_formal_training_entry/exec'
P=E/'cl1330_nuplan_pc_20261222/s07'
A=E/'eval_4090_118_20261212'
D=E/'entry_r2'
def source(p,h=None):
    b=p.read_bytes()
    if h: assert hashlib.sha256(b).hexdigest()==h,(p,h)
    return b.decode('utf-8-sig')
def literal_or_func(p,keys,scope):
    code=ast.parse(source(p))
    block=[s for s in code.body if isinstance(s,ast.FunctionDef) and s.name in keys or isinstance(s,ast.Assign) and any(isinstance(t,ast.Name) and t.id in keys for t in s.targets)]
    assert len(block)==len(keys)
    exec(compile(ast.Module(body=block,type_ignores=[]),str(p),'exec'),scope)
doc=json.loads(source(P/'prod_r1/payload/EVAL_07_118_GPU1.json','48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2'))
for n,h in doc['fields']['entry_code_sha256']['value'].items():source(D/n,h)
sys.path.insert(0,str(D))
import entry_config
mtr=doc.pop('mtr')
values=entry_config.resolve(doc,'train')
assert values['seed']==values['data_order_seed']==int(values['required_process_env']['PYTHONHASHSEED'])==20261007
lineage=json.loads(source(P/'payload/WEIGHTS_07_E40.json','3954b9679ce5ebc4c6812bc2d880df582d527741fe696feb27233555b8590b85'))
assert lineage['a1_eval_config'].endswith('/payload/A1_EVAL_CONFIG.json')
old=json.loads(source(A/'payload/A1_EVAL_CONFIG.json','2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d'))
assert old['seed']==20261006
node=next(v for v in ast.parse(source(D/'train_entry.py')).body if isinstance(v,ast.FunctionDef) and v.name=='resolve_model_config')
overlay=next(v.value for v in node.body if isinstance(v,ast.Assign) and isinstance(v.targets[0],ast.Name) and v.targets[0].id=='overlay')
seed=overlay.values[[ast.literal_eval(k) for k in overlay.keys].index('seed')]
assert ast.unparse(seed)=="values['seed']"
print('Resolved local config, data order and process seed',values['seed'],'vs previous reference',old['seed'])
env={}
source(A/'tools/formal_model_118.py','643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192')
literal_or_func(A/'tools/formal_model_118.py',{'DATA_KEYS','path_free_diff'},env)
def compare(a,b): return [d[0] for d in env['path_free_diff'](a,b) if d[0] not in env['DATA_KEYS']]
candidate=copy.deepcopy(old)
candidate['seed']=values['seed']
print('Reference vs identical other fields with 07 seed, refused paths:',compare(old,candidate))
assert compare(old,candidate)==['/seed']
assert compare(candidate,copy.deepcopy(candidate))==[]
bad=dict(candidate,seed=20261008)
assert compare(candidate,bad)==['/seed']
print('Synthetic self-match passed, 08 substituted for 07 rejected. No assertion about other live differences or model execution.')
