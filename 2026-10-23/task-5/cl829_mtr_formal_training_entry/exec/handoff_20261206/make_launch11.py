"""Adapt the used a0010 launch and startup readback to a0011, bound to the receipt returned by #6151.
recovery10 files are read as templates only and are not re-executed."""
import hashlib, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R10 = HERE / 'recovery10'
R = HERE / 'recovery11'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def adapt(text, mapping):
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def put(name, text):
    (R / name).write_bytes(text.replace('\r\n', '\n').encode())


receipt = R / 'observed/6151/TARGET_NAS_PARSE_RECEIPT.json'
assert sha(receipt) == '131daa51c9308575b355baae876acf2f37bbe1f84296b07970b47b81d6aaaa31'
config06 = R / 'observed/6151/MTR_WOMD_S20261006_NAS.json'
assert sha(config06) == '5e2ec06b4e5c0e56fff2d11e35c382e3b701c32ca3cae50e7dca64eb8d5a744e'
launch_map = {
    'evo_nas_cuda_recovery9': 'evo_nas_cuda_recovery10', 'evo_nas_cuda_recovery10': 'evo_nas_cuda_recovery11',
    'nas_cuda_recovery9': 'nas_cuda_recovery10', 'nas_cuda_recovery10': 'nas_cuda_recovery11',
    'fr9': 'fr10', 'fr10': 'fr11',
    '7b673ea5b212ae65631d8c75f0d8f529435e2a234a003c6cac32baf79fd8d1a0': sha(receipt),
    '5139f793fa8f9910724b3db6bfecbf6f7e08d9f8d37bfde38a2c3f1880fb7425': sha(R / 'run_three_seeds_nas.py'),
    'Third CUDA-timeout': 'Fourth CUDA-timeout', 'epoch21': 'epoch25'}
launch = adapt((R10 / 'launch_resume10.sh').read_text(encoding='utf-8'), launch_map)
put('launch_resume11.sh', launch)
verify_map = {
    'fr10': 'fr11', 'a0010': 'a0011', 'evo_nas_cuda_recovery9': 'evo_nas_cuda_recovery10',
    "step['epoch']==22": "step['epoch']==26", '39923': '47527', '39921': '47525',
    "first['epoch']==22": "first['epoch']==26", "at_completed_epoch']==21": "at_completed_epoch']==25",
    '4b6ce37aaded1449e9021c867f1d333578436b9a0ae3c4f3a074b73e5f347e68': sha(config06)}
verify = adapt((R10 / 'verify_progress10.sh').read_text(encoding='utf-8'), verify_map)
put('verify_progress11.sh', verify)
# One connection: submit, then the bounded startup readback (700 s) in the same session.
put('launch_verify11.sh', launch + 'echo CL829_SUBMIT11_DONE\n' + verify + 'echo CL829_VERIFY11_END\n')
for n in ('launch_resume11.sh', 'verify_progress11.sh', 'launch_verify11.sh'):
    print(n, sha(R / n))
