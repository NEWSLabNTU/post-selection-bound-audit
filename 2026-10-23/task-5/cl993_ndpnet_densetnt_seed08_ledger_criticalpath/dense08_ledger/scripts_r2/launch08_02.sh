nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Launch the DenseTNT 20261008 main ledger on 133 GPU0, detached, as launch07.sh did for 07 (seed, weight, output
# directory and the entry_s08 copy differ). r2 (CL1017-09), supersedes launch08_01.sh: the runtime folder, the weight
# and every output are under /var/tmp/thsxw_dense08_root_20261211 (root partition); free space is checked there. Argument 'dry': every check and a
# write test on that folder, then stop before anything is created or started. Written by make_s08_scripts_r2.py.
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
python3 -B - "$@" <<'PY'
import subprocess, json, datetime, os, hashlib, sys, tempfile
from pathlib import Path
w = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'); root = Path('/var/tmp/thsxw_dense08_root_20261211'); r = root / 'runtime/full_densetnt_20261008'; e = w / 'entry_s08'
DRY = sys.argv[1:] == ['dry']
ENTRY = {"predict_ledger_133.py": "cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e", "run_ledger_133.sh": "50467547be0081e452ea91eaac6b567b13a5914d535ecaf03382e0cb88ca541c"}
for n, d in ENTRY.items():
    assert hashlib.sha256((e / n).read_bytes()).hexdigest() == d, n
WRAP = root / 'run_ledger_08_root.sh'; WRAP_SHA = 'a3ee0ecddba5dd8b0cf37a18779bdc90aa25f86c9ec2243dcf78cddf054505ba'
assert hashlib.sha256(WRAP.read_bytes()).hexdigest() == WRAP_SHA, 'wrapper digest'
ck = root / 'checkpoints/densetnt/20261008'
if DRY and not (ck / 'formal_20261008.complete.json').exists():
    rec = dict(checkpoint_sha256=None); print('DRY weight and receipt not yet in', ck, '(placed by transfer08_root.py)')
else:
    rec = json.loads((ck / 'formal_20261008.complete.json').read_bytes())
    assert rec['epoch'] == 30 and rec['exit_code'] == 0 and rec['run']['seed'] == 20261008, rec
    weight = (ck / 'last.pt').read_bytes()
    assert hashlib.sha256(weight).hexdigest() == rec['checkpoint_sha256'] and len(weight) == rec['bytes']
apps = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,process_name,used_memory', '--format=csv,noheader'],
                      capture_output=True, text=True, check=True).stdout.strip()
if DRY:
    print('DRY compute apps on the card now:', repr(apps))
else:
    assert apps == '', 'compute processes on the card, not launched: ' + apps
v = os.statvfs(str(root)); avail = v.f_bavail * v.f_frsize
assert avail >= 29016860839, ('free bytes below the 07 ledger directory, not launched', avail)
assert not (w / 'ledger_densetnt_20261008').exists() and not (root / 'ledger_densetnt_20261008').exists()
assert not r.exists(), 'runtime folder exists, not launched'
if DRY:
    with tempfile.TemporaryFile(dir=str(root / 'runtime')) as t:
        t.write(b'x' * 1048576); t.flush(); os.fsync(t.fileno())
    print('DRY_OK', json.dumps(dict(entry_sha256=ENTRY, wrapper=str(WRAP), wrapper_sha256=WRAP_SHA, checkpoint_dir=str(ck),
          runtime=str(r), output=str(root / 'ledger_densetnt_20261008'), available_bytes=avail, threshold=29016860839,
          write_test='1 MiB written and synced in ' + str(root / 'runtime'))), flush=True)
    raise SystemExit(0)
r.mkdir(exist_ok=False)
script = r / 'supervise.sh'
script.write_text('''#!/bin/bash
set +e
bash /var/tmp/thsxw_dense08_root_20261211/run_ledger_08_root.sh densetnt 20261008 cuda:0
rc=$?
printf '%s\\n' "$rc" > /var/tmp/thsxw_dense08_root_20261211/runtime/full_densetnt_20261008/exit_code.txt
date -Is > /var/tmp/thsxw_dense08_root_20261211/runtime/full_densetnt_20261008/finished_at.txt
exit "$rc"
''')
with (r / 'run.log').open('xb') as log:
    p = subprocess.Popen(['bash', str(script)], stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                         start_new_session=True, cwd=e)
identity = dict(time=datetime.datetime.now().astimezone().isoformat(), pid=p.pid,
                start_ticks=Path(f'/proc/{p.pid}/stat').read_text().split()[21],
                boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), command=['bash', str(script)],
                model='densetnt', seed=20261008, output=str(root / 'ledger_densetnt_20261008'), entry=str(e),
                wrapper=str(WRAP), wrapper_sha256=WRAP_SHA, disk=str(root),
                entry_sha256=ENTRY, checkpoint_sha256=rec['checkpoint_sha256'], available_bytes=avail,
                gpu=os.environ['CUDA_VISIBLE_DEVICES'], numpy_target=os.environ['PYTHONPATH'])
(r / 'launch.json').write_text(json.dumps(identity, indent=2)); print(json.dumps(identity), flush=True)
PY
