"""Adapt the used a0012 launch and startup readback to a0013, bound to the receipt and seed-06 config returned by the
a0013 stage call. recovery12 files are read as templates only and are not re-executed. Same mapping as
make_launch12.py, one attempt later; epoch and step values come from DEST/FACTS13_USED.json (make_recovery13.py).
usage: python -B make_launch13.py RECEIPT13_FILE CONFIG13_FILE [DEST]   (DEST defaults to recovery13)
"""
import hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R12 = HERE / 'recovery12'
receipt, config06 = Path(sys.argv[1]), Path(sys.argv[2])
R = Path(sys.argv[3]) if len(sys.argv) > 3 else HERE / 'recovery13'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def adapt(text, mapping):
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def checked(name, text, mapping):
    missing = [k for k in mapping if k not in text]
    assert not missing, (name, missing)
    return adapt(text, mapping)


def put(name, text):
    with (R / name).open('xb') as handle:
        handle.write(text.replace('\r\n', '\n').encode())


facts = json.loads((R / 'FACTS13_USED.json').read_bytes())
E, S = facts['completed_epochs'], facts['global_step']
launch_map = {
    'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12', 'evo_nas_cuda_recovery12': 'evo_nas_cuda_recovery13',
    'nas_cuda_recovery11': 'nas_cuda_recovery12', 'nas_cuda_recovery12': 'nas_cuda_recovery13',
    'fr11': 'fr12', 'fr12': 'fr13',
    '2ad0883c904224a8b2a7bf662fa716588646c9d4c8d862ae5118628bb436a83d': sha(receipt),
    '112f8d8d77e3968f703e355fda3ed89d68ec59d5c99f43237a7f4c34ad903519': sha(R / 'run_three_seeds_nas.py'),
    'Fifth CUDA-timeout': 'Sixth CUDA-timeout', 'epoch27': 'epoch%d' % E}
launch = checked('launch', (R12 / 'launch_resume12.sh').read_text(encoding='utf-8'), launch_map)
put('launch_resume13.sh', launch)
verify_map = {
    'fr12': 'fr13', 'a0012': 'a0013', 'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12',
    "step['epoch']==28": "step['epoch']==%d" % (E + 1), '51329': str(S + 2), '51327': str(S),
    "first['epoch']==28": "first['epoch']==%d" % (E + 1), "at_completed_epoch']==27": "at_completed_epoch']==%d" % E,
    'f7816bcbbe742307d15bd969a669421fb1e06e10b72c006ec683e4fb3b685fa1': sha(config06)}
verify = checked('verify', (R12 / 'verify_progress12.sh').read_text(encoding='utf-8'), verify_map)
put('verify_progress13.sh', verify)
# One connection: submit, then the bounded startup readback (700 s) in the same session.
put('launch_verify13.sh', launch + 'echo CL829_SUBMIT13_DONE\n' + verify + 'echo CL829_VERIFY13_END\n')
for n in ('launch_resume13.sh', 'verify_progress13.sh', 'launch_verify13.sh'):
    print(n, sha(R / n))
