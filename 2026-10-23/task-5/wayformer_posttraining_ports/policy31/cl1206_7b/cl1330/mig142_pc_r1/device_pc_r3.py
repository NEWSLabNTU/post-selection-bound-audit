"""PC only. Synthetic device/receipt cases and a source diff. No GPU or study inputs."""
import sys, os, json, hashlib, difflib
from pathlib import Path
from types import SimpleNamespace as NS, ModuleType
from unittest.mock import patch
H=Path(__file__).resolve().parent
Q=H.parents[1]
T=Q.parents[2]
def same(x):
    if not x: raise AssertionError('unexpected result')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
tree=T/'cl1306_keyan10/nuplan/TREE.tsv'
same(sha(tree)=='0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83')
base=T/'cl1302_keyan10_preparation/wf142/r3/host142/forward142.py'
splitfile=H.parent/'split/split.py'
f=H/'joint_lf/forward142.py'
for p,h in [(base,'d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588'),
            (f,'e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88'),
            (splitfile,'7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3'),
            (Q/'host142r2/census.py','234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635')]:
    same(sha(p)==h)
    print(p.name,h)
a=base.read_text(encoding='utf8')
b=f.read_text(encoding='utf8')
same(a[a.index("SOURCE="):a.index("    require(seed in LOCKS and os.environ")]==b[b.index("SOURCE="):b.index("    mig=admit_device")])
same(a[a.index("    from model import production_adapter"):].replace("gpu=GPU,","gpu=mig,").replace("result['gpu']==GPU","result['gpu']==PIN142['mig_uuid']")==b[b.index("    from model import production_adapter"):])
print('identical locks, controls, model, math, packing, ledger readback and recheck except GPU refs')
with (H/'joint.diff').open('x',encoding='utf8',newline='') as out:
    out.writelines(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'TREE/forward142.py','joint_lf/forward142.py'))
sys.path[:0]=[str(f.parent),str(splitfile.parent),str(Q/'host142r2')]
import forward142 as fw
import split
pin=dict(host='arm-a100',physical_index=0,parent_uuid='GPU-d675772b-2b14-5155-8855-14786b425f58',
         mig_uuid='MIG-1f985427-c4d5-5325-8248-9d6294931ce8',profile='7g.40gb',driver='570.124.06',
         total_mib=40443,cuda_total_bytes=42406903808,gi=0,ci=0)
mig=pin['mig_uuid']
old='GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
driver=pin['parent_uuid']+', 570.124.06, Enabled'
floor=12345 # synthetic only
def admission(obs=None,visible=mig,card=driver,permit=None,host='arm-a100',workspace=':4096:8'):
    measurement=dict(pin,cuda_uuid=mig,free_mib=floor,visible_count=1,cuda_index=0)
    measurement.update(obs or {})
    grant=dict(minimum_free_MiB=floor,coordinator_clearance=True,accepted_comparison='a'*64)
    grant.update(permit or {})
    ctx=NS(permit=grant,observe_device142=lambda:measurement)
    with patch.dict(os.environ,dict(CUDA_VISIBLE_DEVICES=visible,CUBLAS_WORKSPACE_CONFIG=workspace)),patch('socket.gethostname',return_value=host),patch('subprocess.check_output',return_value=card) as cmd:
        got=fw.admit_device(ctx,20261007,dict(comparison=dict(sha256='a'*64)))
        same(cmd.call_args[0][0][1:3]==['-i','0'])
        return got
def reject(name,func,*args,**kw):
    try:func(*args,**kw)
    except ValueError:print('expected reject',name)
    else:raise AssertionError(name)
same(admission(obs={'compute_rows':2})==mig)
print('pass synthetic exact floor')
for key,v in dict(host='other',parent_uuid=old,mig_uuid=old,physical_index=1,profile='1g.5gb',
                  gi=1,ci=1,driver='other',total_mib=40960,cuda_total_bytes=40443*1048576,visible_count=2,
                  cuda_index=1,cuda_uuid=old,free_mib=floor-1).items():
    reject(key,admission,obs={key:v})
for key,kw in [('wrong parent query',dict(card=old+', 570.124.06, Enabled')),
               ('driver query',dict(card=driver.replace('.06','.05'))),
               ('disabled',dict(card=driver.replace('Enabled','Disabled'))),
               ('visibility',dict(visible=old)),('workspace',dict(workspace='')),
               ('clearance',dict(permit=dict(coordinator_clearance=False))),
               ('comparison',dict(permit=dict(accepted_comparison='b'*64)))]:
    reject(key,admission,**kw)
# Only administrative receipt shapes. No ledger, window, prediction, or model I/O.
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(x).hexdigest()
def check_receiver(seed):
    tag='s'+str(seed)
    launch,ck,conf=fw.LOCKS[seed]
    model=dict(model='Wayformer',epoch=150,checkpoint_sha256=ck,config_sha256=conf,source_sha256=fw.SOURCE,
               torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest')
    src={'forward142.py':sha(f),'split.py':sha(splitfile)}
    root=Path('mock')
    def ref(name):return dict(path=str(name),sha256=digest(str(name).encode()))
    p=dict(common=ref('common'),preflight=ref('inputs'),cache_sha256='a'*64,windows=1,actions=1)
    names={'header':'HEADER','index':'INDEX','completion':'COMPLETE','controls':'controls'}
    refs={k:ref(root/(tag+'.controls.json') if k=='controls' else root/tag/(name+'.json')) for k,name in names.items()}
    pins={name:refs[k]['sha256'] for k,name in names.items()}
    remote=dict(p,seed=seed,gpu=mig,model=model,**{k:dict(v,path='remote/'+k) for k,v in refs.items()})
    remote['controls']['input_preflight']=p['preflight']
    saved=canonical(remote)
    result=split.local_seed(seed,p,pins,remote,mig,refs)
    same(canonical(remote)==saved)
    header={}
    index=dict(header_sha256=pins['HEADER'])
    values={'models':dict(launch={str(seed):dict(sha256=launch)},checkpoints={},terminal08=True),
            refs['index']['path']:index,refs['header']['path']:header,refs['controls']['path']:{},
            refs['completion']['path']:dict(ledger_sha256=pins['INDEX'],windows=1,actions=1)}
    ctx=NS(root=root,config=dict(sources=src,models='models'),read=lambda r:values[r if isinstance(r,str) else r['path']],bound=ref)
    marker=NS(index=index,header=header,windows=[dict(actions=[None])])
    def check04(*args,expected_model,tool):
        same(expected_model==model and tool==digest(canonical(src)) and args[2]=='formal')
        return marker
    storage=NS(canonical=canonical,digest=digest)
    with patch.dict(sys.modules,{'control04':NS(recheck04=check04),'wfledger':ModuleType('wfledger'),'wfledger.storage':storage}):
        same(fw.recheck_seed(ctx,seed,p,result) is marker)
        reject('old GPU '+tag,fw.recheck_seed,ctx,seed,p,dict(result,gpu=old))
        print('pass recheck receipt and 142 source map',tag)
for seed in fw.LOCKS:check_receiver(seed)
same('torch' not in sys.modules and 'model' not in sys.modules)
print('PASS PC only')