import pathlib,json,hashlib,torch,numpy as np
B=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
def read(n):
 root=B/n/'runtime'/n
 steps=list(root.glob('runs/*/step_log_rank0.jsonl'));assert len(steps)==1
 rows=[json.loads(x) for x in steps[0].read_text().splitlines()]
 assert len(rows)==64 and rows[-1]['global_step']==64,(len(rows),rows[-1]['global_step'])
 lineage=[json.loads(x) for x in (root/'RUN_LINEAGE.jsonl').read_text().splitlines()]
 checkpoints=[r for r in lineage if 'checkpoint_path' in r]
 if not checkpoints:
  paths=list(root.glob('checkpoints/*.ckpt'))
  if not paths:paths=list(root.rglob('*.ckpt'))
  assert len(paths)==1,paths;p=paths[0]
 else:p=pathlib.Path(checkpoints[-1]['checkpoint_path'])
 ck=torch.load(p,map_location='cpu',weights_only=False);assert ck['global_step']==64
 return rows,ck['state_dict'],p
x,a,pa=read('short_a');y,b,pb=read('short_b')
loss_diffs=[i+1 for i,(u,v) in enumerate(zip(x,y)) if (u['loss_dtype'],u['loss_hex'])!=(v['loss_dtype'],v['loss_hex'])]
assert list(a)==list(b)
param_diffs=[k for k in a if a[k].dtype!=b[k].dtype or a[k].shape!=b[k].shape or a[k].numpy().tobytes()!=b[k].numpy().tobytes()]
r=dict(status='PASS' if not loss_diffs and not param_diffs else 'STOP_DETERMINISM',steps=64,loss_differing_steps=loss_diffs,state_tensor_count=len(a),state_tensor_differences=param_diffs,checkpoint_paths=[str(pa),str(pb)],loss_bytes_sha256=hashlib.sha256(''.join(r['loss_hex'] for r in x).encode()).hexdigest())
(B/'short_repeat_result.json').write_text(json.dumps(r,indent=2));print(json.dumps(r));assert r['status']=='PASS'
