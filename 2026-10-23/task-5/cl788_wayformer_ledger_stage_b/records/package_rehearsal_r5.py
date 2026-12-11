"""Assemble the file-bound r5 package and verify I1's local source relation."""
from hashlib import sha256
import io
import json
from pathlib import Path
import tarfile

root = Path(__file__).resolve().parents[2]
task = root/'cl788_wayformer_ledger_stage_b'
records = task/'records'
cache = records/'rehearsal_r5_exec_01'
code = task/'SHA256SUMS_CL788_CODE_r5.txt'
DOCS = {
  'GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md':'5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b',
  'GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md':'cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd',
  'SUPPLEMENT_04_CL788_I1_I3_SCOPE.md':'3461fa4777a7de7fe6326ebe02087cf57c8f6c06bc3146db98f38561230ff777'
}

def sha(data):
    return sha256(data).hexdigest()

def bound(path, expected):
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f'file differs from bound digest: {path}')
    return data

local = root/'cl649_three_model_tech_survey/repos/UniTraj/unitraj'
pinned_model = '98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873'
pinned_base = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
model = sha((local/'models/wayformer/wayformer.py').read_bytes().replace(b'\r\n',b'\n'))
base = sha((local/'datasets/base_dataset.py').read_bytes().replace(b'\r\n',b'\n'))
print(f'I1 local normalized model: observed={model} expected={pinned_model}')
print(f'I1 local normalized dataset: observed={base} expected_different_from={pinned_base}')
if model != pinned_model or base == pinned_base:
    raise ValueError('local source relation disagrees with supplement 04')

watch_root = root/'cl471_wayformer_training/remote/ssh142_log/0177_10.2.15.142'
watch_meta = json.loads((watch_root/'meta.json').read_bytes())
if watch_meta['rc'] != 0:
    raise ValueError('live resource guard snapshot failed')
watch_raw = bound(watch_root/'stdout.txt', watch_meta['stdout_sha256']).decode().splitlines()
watch = next(json.loads(x.split(' ',1)[1]) for x in watch_raw if x.startswith('CL788_142_TRAINING '))
space = next(json.loads(x.split(' ',1)[1]) for x in watch_raw if x.startswith('CL788_142 '))
if not space['gpu0_idle'] or not space['enough_space']:
    raise ValueError('current GPU or work disk precondition failed')

contents = {f'runmeta/{n}':bound(task/n,d) for n,d in DOCS.items()}
manifest = bound(code,'5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a')
contents[code.relative_to(root).as_posix()] = manifest
for line in manifest.decode().splitlines():
    expected,file = line.split('  ',1)
    contents[file] = bound(root/file,expected)
runner = records/'run_rehearsal_step_r5.py'
contents[runner.name] = runner.read_bytes()
contents['runmeta/training_watch_142.json'] = (json.dumps(dict(
    snapshot_sha256=watch_meta['stdout_sha256'], timing=watch['timing'], training_pid=watch['pid'],
    timing_device=watch['timing_device'], timing_inode=watch['timing_inode']),sort_keys=True)+'\n').encode()
cache.mkdir()
output = cache/'CL788_RESUME_CODE_R5.tar'
with output.open('xb') as stream, tarfile.open(fileobj=stream,mode='w') as target:
    for file,raw in sorted(contents.items()):
        info = tarfile.TarInfo(file)
        info.size,info.mode,info.mtime = len(raw),0o600,0
        target.addfile(info,io.BytesIO(raw))
print(f'R5_PACKAGE {output.name} {sha(output.read_bytes())} members={len(contents)}')
print(f'R5_OPERATOR {sha(runner.read_bytes())}')
