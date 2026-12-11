"""Run one separately released, label-free tail segment of the MTR 06 certificate."""
import io, json, hashlib, os, sys, time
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
input_root=Path(sys.argv[2]).resolve()
out_root=Path(sys.argv[3]).resolve()
manifest_bytes=(input_root/'INPUT.json').read_bytes()
selection_bytes=(input_root/'SELECTION.json').read_bytes()
assert hashlib.sha256(manifest_bytes).hexdigest()=='a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390'
assert hashlib.sha256(selection_bytes).hexdigest()=='630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e'
items=json.loads(manifest_bytes)['windows']
selected=json.loads(selection_bytes)['windows']
lo,hi=map(int,sys.argv[4:6])
assert 0<lo<hi<=len(items)==len(selected)==5858
n_expected=sum(row['n_actions'] for row in selected[lo:hi])
assert 0<n_expected<=450000
out_root.mkdir()
(out_root/'w').mkdir()
start=time.monotonic()
rows=[]
for item,w in zip(items[lo:hi],selected[lo:hi]):
    m,a,h,_=b.load_window(input_root,item)
    assert m['window_id']==w['window_id'] and h==w['npz_sha256']
    arrays,side=b.entry.run_window(adapter,m,a,1)
    n=len(arrays['a_type'])
    assert n==w['n_actions'] and side['batches']==[1]*n
    side.update(input_sha256=h,seed=b.SEED,packing='certificate',
                checkpoint_sha256='37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9')
    b.entry.prediction_view(arrays,side)
    p=io.BytesIO()
    b.np.savez(p,side_json=b.np.frombuffer(b.canonical_json(side).encode(),dtype=b.np.uint8),**arrays)
    rel='w/'+b.shard_key(m['window_id'])+'.npz'
    digest=b.atomic_write_bytes(str(out_root/rel),p.getvalue())
    rows.append(dict(window_id=m['window_id'],file=rel,sha256=digest,n_actions=n))
    if len(rows)%50==0:
        print('S06_PART_PROGRESS',len(rows),sum(r['n_actions'] for r in rows),flush=True)
n=sum(r['n_actions'] for r in rows)
assert n==n_expected
b.atomic_write_bytes(str(out_root/'SEGMENT.jsonl'),''.join(b.canonical_json(r)+'\n' for r in rows).encode())
b.atomic_write_json(str(out_root/'SEGMENT_RESULT.json'),{'range_zero_based':[lo,hi],'windows':len(rows),
    'actions':n,'wall_seconds':time.monotonic()-start,'batch_size':1,'gpu_uuid':os.environ['CUDA_VISIBLE_DEVICES'],
    'torch':b.torch.__version__,'packing':'certificate','input_manifest_sha256':hashlib.sha256(manifest_bytes).hexdigest(),
    'selection_sha256':hashlib.sha256(selection_bytes).hexdigest(),
    'entry_sha256':b.sha256_file(__file__),'checkpoint_sha256':b.sha256_file(str(ckpt)),
    'finished_utc':b.utc()})
print('S06_PART_DONE',lo,hi,len(rows),n,flush=True)

