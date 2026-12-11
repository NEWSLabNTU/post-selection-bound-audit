"""Single 133 replay of four completed, label-free MTR WOMD 06 windows."""
import json, hashlib, os, sys, time
from pathlib import Path

root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'code/derived'))
for name in ('MetaDrive','ScenarioNet'):
    p=root/'repos'/name
    if p.is_dir():
        sys.path.append(str(p))
import womd_throughput_gpu0 as b

def digest(x):
    return hashlib.sha256(b.np.ascontiguousarray(x).tobytes()).hexdigest()

doc, values, _ = b.load_run_config(str(root/'run_config.json'),
    'efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548')
values['unitraj_root']=str(root/'src')
for name in ('upstream_config_yaml','method_yaml'):
    x=values[name]
    x['path']=str(root/'src'/Path(x['path']).relative_to('/home/thsxw/cl870_mtr_5090_short/src'))
values['mtr']['anchors']['path']=str(root/'intention_A.pkl')
assert b.sha256_file(str(root/'intention_A.pkl'))==values['mtr']['anchors']['sha256']
assert b.torch.__version__=='2.11.0+cu128' and b.torch.version.cuda=='12.8'
env=dict(values['required_process_env'],CUDA_VISIBLE_DEVICES='GPU-d009f623-6933-aef3-659f-46d609b322b8')
assert {k:os.environ.get(k) for k in env}==env
mods,_=b.import_entry_package(str(root/'entry_evo'),values)
ckpt=root/'epoch40.ckpt'
assert b.sha256_file(str(ckpt))=='37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9'
receipt=json.loads((root/'tensor_receipt.json').read_bytes())
model,nms,_=b.build_route_model(mods,values,str(ckpt),receipt)
b.torch.cuda.set_device('cuda:0')
adapter=b.mtr_adapter.Adapter(model,nms,b.mtr_predictions,{'seed':b.SEED,'mode':'real'},'cuda:0')
samples=json.loads((root/'SAMPLES.json').read_bytes())
print('BENCH_START',b.utc(),b.torch.cuda.get_device_name(),b.torch.__version__,flush=True)
started=time.monotonic()
total=0
matches=True
for row in samples:
    t=time.monotonic()
    m, a, _, _=b.load_window(root/'inputs',row['item'])
    out,side=b.entry.run_window(adapter,m,a,1)
    count=len(out['a_type'])
    assert count==row['actions'] and side['batches']==[1]*count
    mismatch=[k for k,h in row['hashes'].items() if k not in out or digest(out[k])!=h]
    matches=matches and not mismatch
    total+=count
    print('BENCH_WINDOW',json.dumps({'ordinal':row['ordinal'],'actions':count,'seconds':time.monotonic()-t,'mismatch':mismatch}),flush=True)
seconds=time.monotonic()-started
print('BENCH_COMPLETE',json.dumps({'windows':len(samples),'actions':total,'seconds':seconds,
    'actions_per_second':total/seconds,'matches':matches}),flush=True)

