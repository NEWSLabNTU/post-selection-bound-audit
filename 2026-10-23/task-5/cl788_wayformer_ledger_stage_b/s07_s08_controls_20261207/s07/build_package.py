"""Create a fresh scoped package from exact existing sources; no inference."""
from pathlib import Path
from hashlib import sha256
import json,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];P=HERE/'package'
P.mkdir()
files={'controls_s07.py':HERE/'controls_s07.py','model.py':ROOT/'cl788_wayformer_ledger_stage_b/code/model.py',
       'PRODUCTION_BINDINGS.json':ROOT/'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'}
files.update({'wfledger/'+p.name:p for p in (ROOT/'cl471_wayformer_training/cl787_stage_a/wfledger').glob('*.py')})
hashes={}
for name,p in sorted(files.items()):
    target=P/name;target.parent.mkdir(exist_ok=True)
    with target.open('xb') as f:f.write(p.read_bytes())
    hashes[name]=sha256(target.read_bytes()).hexdigest()
request=dict(schema='cl788-s07-label-free-controls-v1',work='/tmp3/thsxw_wf/cl788/controls_s07_20261207_01',seed=20261007,
    historical_field='11 月无绑定记录',package_files=hashes,
    checkpoint=dict(path='/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt',sha256='1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f'),
    cache=dict(path='/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive',sha256='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'),
    preflight=dict(path='/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/input_check/INPUT_PREFLIGHT.json',sha256='da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9'),
    speed=dict(path='/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/input_check/SPEED_WINDOWS.json',sha256='3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e'),
    model_bindings=dict(path='/tmp3/thsxw_wf/cl788/controls_s07_20261207_01/package/PRODUCTION_BINDINGS.json',sha256=hashes['PRODUCTION_BINDINGS.json']),
    original_control=dict(path='/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/model_check.json',sha256='97f64e1c81d4a51324d79cbf19beb81ced8a31ca886a6f85e55d3db6fa314dd2'),
    minimum_free_bytes=28*1024**3,registered_method='CL143 B10; fixed two arms, original repeat, P1/P2/P3; independent CL131 batch_flip layouts with Amendment03 comparison',
    authorization=dict(dispatch='SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md',sha256='8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7'))
with (HERE/'PREPARE_REQUEST.json').open('x',encoding='utf-8') as f:json.dump(request,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
with (HERE/'PACKAGE_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump(hashes,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(dict(files=hashes,request_sha256=sha256((HERE/'PREPARE_REQUEST.json').read_bytes()).hexdigest()),sort_keys=True))
