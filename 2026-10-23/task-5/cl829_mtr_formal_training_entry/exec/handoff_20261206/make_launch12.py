"""Adapt the used a0011 launch and startup readback to a0012, bound to the receipt returned by #6181.
recovery11 files are read as templates only and are not re-executed."""
import hashlib, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R11 = HERE / 'recovery11'
R = HERE / 'recovery12'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def adapt(text, mapping):
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def put(name, text):
    (R / name).write_bytes(text.replace('\r\n', '\n').encode())


receipt = R / 'observed/6181/TARGET_NAS_PARSE_RECEIPT.json'
assert sha(receipt) == '2ad0883c904224a8b2a7bf662fa716588646c9d4c8d862ae5118628bb436a83d'
config06 = R / 'observed/6181/MTR_WOMD_S20261006_NAS.json'
assert sha(config06) == 'f7816bcbbe742307d15bd969a669421fb1e06e10b72c006ec683e4fb3b685fa1'
launch_map = {
    'evo_nas_cuda_recovery10': 'evo_nas_cuda_recovery11', 'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12',
    'nas_cuda_recovery10': 'nas_cuda_recovery11', 'nas_cuda_recovery11': 'nas_cuda_recovery12',
    'fr10': 'fr11', 'fr11': 'fr12',
    '131daa51c9308575b355baae876acf2f37bbe1f84296b07970b47b81d6aaaa31': sha(receipt),
    'e9f8541ba5b2814fb16bc1658bc2fc1e978eba79e1899b3ac80092980ff829e2': sha(R / 'run_three_seeds_nas.py'),
    'Fourth CUDA-timeout': 'Fifth CUDA-timeout', 'epoch25': 'epoch27'}
launch = adapt((R11 / 'launch_resume11.sh').read_text(encoding='utf-8'), launch_map)
put('launch_resume12.sh', launch)
verify_map = {
    'fr11': 'fr12', 'a0011': 'a0012', 'evo_nas_cuda_recovery10': 'evo_nas_cuda_recovery11',
    "step['epoch']==26": "step['epoch']==28", '47527': '51329', '47525': '51327',
    "first['epoch']==26": "first['epoch']==28", "at_completed_epoch']==25": "at_completed_epoch']==27",
    '5e2ec06b4e5c0e56fff2d11e35c382e3b701c32ca3cae50e7dca64eb8d5a744e': sha(config06)}
verify = adapt((R11 / 'verify_progress11.sh').read_text(encoding='utf-8'), verify_map)
put('verify_progress12.sh', verify)
# One connection: submit, then the bounded startup readback (700 s) in the same session.
put('launch_verify12.sh', launch + 'echo CL829_SUBMIT12_DONE\n' + verify + 'echo CL829_VERIFY12_END\n')
for n in ('launch_resume12.sh', 'verify_progress12.sh', 'launch_verify12.sh'):
    print(n, sha(R / n))
