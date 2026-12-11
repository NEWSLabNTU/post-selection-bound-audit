"""Bind already-observed source digests and package one exclusive 08 deployment."""
from pathlib import Path
from hashlib import sha256
import base64,json
task=Path(__file__).resolve().parents[1];root=task.parent
specs=[('records/cl788_s08_shared_admission_v1.py','cl788_s08_shared_admission_v1.py','1b00416b7ffa2a2cbb0883c94d42f830965351c6b3e8ed36564241e34e619d07'),
 ('records/run_s08_stage_shared_v1.py','run_s08_stage_shared_v1.py','8ad367c403a5776b93fd2ecebc9162cd56ca518411fe6dd1bdc59401d7085e22'),
 ('records/run_s08_segmented_20261205.py','run_s08_segmented_20261205.py','15f4d85590909a1cf6a4131f313e6ec72152c3ec8e09c884860987c754fd5e73'),
 ('OWNER_AUTHORIZATION_S08_SEGMENTED_20261205.md','OWNER_AUTHORIZATION_S08_SEGMENTED_20261205.md','b5fa346794a6f330c88b0350bd59f53cb683fd5007315160dd769b73027d8c1b'),
 ('REVIEW_S08_REQUIRED_AND_GPU0_SHARING_20261205.md','REVIEW_S08_REQUIRED_AND_GPU0_SHARING_20261205.md','d2ac6278b4283950071c33aff9db71766bf7079c0061e512c7e11006e949b94c'),
 ('SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md','SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md','6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685')]
payload=[]
for rel,name,want in specs:
    raw=(task/rel).read_bytes()
    if sha256(raw).hexdigest()!=want:raise ValueError('source changed: '+rel)
    payload.append(dict(name=name,sha256=want,data=base64.b64encode(raw).decode()))
p=root/'cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json';raw=p.read_bytes();want='c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb'
if sha256(raw).hexdigest()!=want:raise ValueError('input binding changed')
payload.append(dict(name='PAIR_INPUT_BINDINGS.json',sha256=want,data=base64.b64encode(raw).decode()))
target='/tmp3/thsxw_wf/cl788/full02_20261130_r6'
cfg=dict(schema='cl788-s08-segmented-sharing-v1',seed=20261008,status='owner_approved',python='/home/thsxw/cl464/venv310/bin/python',
 minimum_free_bytes=28*1024**3,budget_basis=dict(formal_seed07_max_reserved_bytes=27913093120,formal_gpu_sha256='4b95273efa6089742bc65860b5f1e5012033ca2542d5904f12313d69e4a30938',additional_context_budget='rounded to 28 GiB total'),
 predecessor_launch_sha256='96b5b57f698426ecc25ff48e599df1aa84567230c72b62c5265859bfed538cf1',predecessor_plan_sha256='97632efe277c4a26b03cdda78cd90a7b89bd80793210e6b66de04d22f9f8e3f2',
 r7_manifest_sha256='e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4',
 files={r['name']:r['sha256'] for r in payload},original_files={
 target+'/bundle/run_full_ledger02.py':'af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a',
 target+'/bundle_r7/run_full_ledger02_r7.py':'6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d',
 target+'/coordinate_full02.py':'237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518'},
 sequence='08 model_check/formal share only with pinned 07 certificate; publish formal-ready; wait 07 full terminal/disposition; native 08 certificate/audit/compare/access/delivery',
 interruption='Stop only own 08 initial group on 07 handoff, preserve raw partial windows; use existing new-directory resume route after interruption, no automatic overwrite.')
cfgraw=(json.dumps(cfg,sort_keys=True,indent=2)+'\n').encode();cfgpath=task/'S08_SEGMENTED_RELEASE_v1.json'
with cfgpath.open('xb') as f:f.write(cfgraw)
cfgsha=sha256(cfgraw).hexdigest();payload.append(dict(name='S08_SEGMENTED_RELEASE.json',sha256=cfgsha,data=base64.b64encode(cfgraw).decode()))
body=r'''#!/usr/bin/env bash
set -eu
umask 077
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os,subprocess
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');work=root/'seed_20261008'
payload=PAYLOAD
for r in payload:
    if sha256(base64.b64decode(r['data'])).hexdigest()!=r['sha256']:raise ValueError('payload differs')
work.mkdir()
for r in payload:
    p=work/r['name']
    with p.open('xb') as f:f.write(base64.b64decode(r['data']));f.flush();os.fsync(f.fileno())
    if sha256(p.read_bytes()).hexdigest()!=r['sha256']:raise ValueError('landed file differs')
print('S08_SEGMENTED_DEPLOYED',json.dumps(dict(path=str(work),files=[dict(name=r['name'],sha256=r['sha256']) for r in payload]),sort_keys=True),flush=True)
subprocess.run(['/home/thsxw/cl464/venv310/bin/python','-B',str(work/'run_s08_segmented_20261205.py'),'launch','--release-sha','CONFIG_SHA'],check=True,stdin=subprocess.DEVNULL)
PY
'''
body=body.replace('PAYLOAD',repr(payload)).replace('CONFIG_SHA',cfgsha)
launch=task/'records/deploy_launch_s08_segmented_20261205_01_142.sh'
with launch.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print(json.dumps(dict(release=str(cfgpath),release_sha256=cfgsha,launcher=str(launch),launcher_sha256=sha256(launch.read_bytes()).hexdigest()),sort_keys=True))
