nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Launch the DenseTNT 20261008 main ledger on 133 GPU0, detached, as launch07.sh did for 07 (seed, weight, output
# directory and the entry_s08 copy differ). Written by dense08_ledger/tools/make_s08_scripts.py.
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
python3 -B - <<'PY'
import subprocess, json, datetime, os, hashlib
from pathlib import Path
w = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'); r = w / 'runtime/full_densetnt_20261008'; e = w / 'entry_s08'
ENTRY = {"predict_ledger_133.py": "cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e", "run_ledger_133.sh": "50467547be0081e452ea91eaac6b567b13a5914d535ecaf03382e0cb88ca541c"}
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
assert avail >= 29016860839, ('free bytes below the 07 ledger directory, not launched', avail)
assert not (w / 'ledger_densetnt_20261008').exists()
r.mkdir(exist_ok=False)
script = r / 'supervise.sh'
script.write_text('''#!/bin/bash
set +e
bash /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry_s08/run_ledger_133.sh densetnt 20261008 cuda:0
rc=$?
printf '%s\\n' "$rc" > /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/full_densetnt_20261008/exit_code.txt
date -Is > /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/full_densetnt_20261008/finished_at.txt
exit "$rc"
''')
with (r / 'run.log').open('xb') as log:
    p = subprocess.Popen(['bash', str(script)], stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                         start_new_session=True, cwd=e)
identity = dict(time=datetime.datetime.now().astimezone().isoformat(), pid=p.pid,
                start_ticks=Path(f'/proc/{p.pid}/stat').read_text().split()[21],
                boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(), command=['bash', str(script)],
                model='densetnt', seed=20261008, output=str(w / 'ledger_densetnt_20261008'), entry=str(e),
                entry_sha256=ENTRY, checkpoint_sha256=rec['checkpoint_sha256'], available_bytes=avail,
                gpu=os.environ['CUDA_VISIBLE_DEVICES'], numpy_target=os.environ['PYTHONPATH'])
(r / 'launch.json').write_text(json.dumps(identity, indent=2)); print(json.dumps(identity), flush=True)
PY
