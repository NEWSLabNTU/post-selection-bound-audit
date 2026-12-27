"""Write the 133 scripts for the DenseTNT 20261008 main ledger: entry_s08 deployment and the detached launch.

Usage: python -B make_s08_scripts.py <T5 root>
Outputs (never overwritten) in dense08_ledger/scripts/:
  deploy_entry_s08_01.sh  copies $W/entry to $W/entry_s08 after checking every file against the 133 manifest, then
                          replaces the two seed-naming files with the entry_s08 copies (digests checked)
  launch08_01.sh          launch07.sh with seed 20261008 and entry_s08; before launching it checks the entry_s08
                          digests, the 133 completion receipt against last.pt, no compute process on the card,
                          free bytes >= the 07 ledger directory, and that the output and runtime paths are absent
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

t5 = Path(sys.argv[1])
here = Path(__file__).resolve().parents[1]
prep = t5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
manifest = json.loads((prep / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']
bound = {k.split('/', 1)[1]: v for k, v in manifest.items() if k.startswith('entry/')}
new = {}
for name in ('predict_ledger_133.py', 'run_ledger_133.sh'):
    data = (here / 'entry_s08' / name).read_bytes()
    new[name] = (base64.b64encode(data).decode('ascii'), hashlib.sha256(data).hexdigest())
want = dict(bound)
want.update({n: d for n, (b, d) in new.items()})
D07 = 29016860839  # du -sb of ledger_densetnt_20261007, n0_entry/records/cond133_dense08_01.txt
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
GPU = 'GPU-d009f623-6933-aef3-659f-46d609b322b8'

deploy = f'''nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Deploy the seed-08 entry copy on 133 (dense08_ledger/tools/make_s08_scripts.py). Writes only $W/entry_s08.
set -eu
python3 -B - <<'PY'
import base64, hashlib, json, shutil
from pathlib import Path
W = Path('{W}')
SRC, DST = W / 'entry', W / 'entry_s08'
BOUND = {json.dumps(bound, sort_keys=True)}
NEW = {json.dumps(new, sort_keys=True)}
WANT = {json.dumps(want, sort_keys=True)}
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
names = sorted(p.name for p in SRC.iterdir())
assert all((SRC / n).is_file() for n in names), names
observed = {{n: sha(SRC / n) for n in names}}
print('SOURCE', json.dumps(observed, sort_keys=True), flush=True)
assert observed == BOUND, 'entry differs from the 133 manifest: nothing written'
assert not DST.exists(), 'entry_s08 exists: nothing written'
DST.mkdir()
for n in names:
    shutil.copy2(SRC / n, DST / n)
for n, (b64, digest) in NEW.items():
    data = base64.b64decode(b64)
    assert hashlib.sha256(data).hexdigest() == digest
    (DST / n).write_bytes(data)
final = {{n: sha(DST / n) for n in sorted(p.name for p in DST.iterdir())}}
print('ENTRY_S08', json.dumps(final, sort_keys=True), flush=True)
assert final == WANT, 'entry_s08 digests differ'
print('DEPLOY_PASS', flush=True)
PY
'''

entry_s08 = {n: d for n, (b, d) in new.items()}
launch = f'''nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Launch the DenseTNT 20261008 main ledger on 133 GPU0, detached, as launch07.sh did for 07 (seed, weight, output
# directory and the entry_s08 copy differ). Written by dense08_ledger/tools/make_s08_scripts.py.
set -eu
W={W}
export PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES={GPU}
python3 -B - <<'PY'
import subprocess, json, datetime, os, hashlib
from pathlib import Path
w = Path('{W}'); r = w / 'runtime/full_densetnt_20261008'; e = w / 'entry_s08'
ENTRY = {json.dumps(entry_s08, sort_keys=True)}
for n, d in ENTRY.items():
    assert hashlib.sha256((e / n).read_bytes()).hexdigest() == d, n
ck = w / 'checkpoints/densetnt/20261008'
rec = json.loads((ck / 'formal_20261008.complete.json').read_bytes())
assert rec['epoch'] == 30 and rec['exit_code'] == 0 and rec['run']['seed'] == 20261008, rec
weight = (ck / 'last.pt').read_bytes()
assert hashlib.sha256(weight).hexdigest() == rec['checkpoint_sha256'] and len(weight) == rec['bytes']
apps = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,process_name,used_memory', '--format=csv,noheader'],
                      capture_output=True, text=True, check=True).stdout.strip()
assert apps == '', 'compute processes on the card, not launched: ' + apps
v = os.statvfs(str(w)); avail = v.f_bavail * v.f_frsize
assert avail >= {D07}, ('free bytes below the 07 ledger directory, not launched', avail)
assert not (w / 'ledger_densetnt_20261008').exists()
r.mkdir(exist_ok=False)
script = r / 'supervise.sh'
script.write_text(\'\'\'#!/bin/bash
set +e
bash {W}/entry_s08/run_ledger_133.sh densetnt 20261008 cuda:0
rc=$?
printf '%s\\\\n' "$rc" > {W}/runtime/full_densetnt_20261008/exit_code.txt
date -Is > {W}/runtime/full_densetnt_20261008/finished_at.txt
exit "$rc"
\'\'\')
with (r / 'run.log').open('xb') as log:
    p = subprocess.Popen(['bash', str(script)], stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                         start_new_session=True, cwd=e)
identity = dict(time=datetime.datetime.now().astimezone().isoformat(), pid=p.pid,
                start_ticks=Path(f'/proc/{{p.pid}}/stat').read_text().split()[21],
                boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), command=['bash', str(script)],
                model='densetnt', seed=20261008, output=str(w / 'ledger_densetnt_20261008'), entry=str(e),
                entry_sha256=ENTRY, checkpoint_sha256=rec['checkpoint_sha256'], available_bytes=avail,
                gpu=os.environ['CUDA_VISIBLE_DEVICES'], numpy_target=os.environ['PYTHONPATH'])
(r / 'launch.json').write_text(json.dumps(identity, indent=2)); print(json.dumps(identity), flush=True)
PY
'''
out = here / 'scripts'
for name, text in (('deploy_entry_s08_01.sh', deploy), ('launch08_01.sh', launch)):
    with (out / name).open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(name, hashlib.sha256(text.encode('utf-8')).hexdigest())
print('bound entry files', len(bound), 'entry_s08', json.dumps(entry_s08, sort_keys=True))
