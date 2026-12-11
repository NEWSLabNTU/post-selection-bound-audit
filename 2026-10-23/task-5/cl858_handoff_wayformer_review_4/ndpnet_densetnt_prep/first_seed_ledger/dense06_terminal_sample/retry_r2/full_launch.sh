set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
python3 -B - <<'PY'
import subprocess,json,datetime,os
from pathlib import Path
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'); r=w/'runtime/full_densetnt_20261006'
assert not (w/'ledger_densetnt_20261006').exists()
r.mkdir(exist_ok=False)
script=r/'supervise.sh'
script.write_text('''#!/bin/bash
set +e
bash /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry/run_ledger_133.sh densetnt 20261006 cuda:0
rc=$?
printf '%s\\n' "$rc" > /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/full_densetnt_20261006/exit_code.txt
date -Is > /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/full_densetnt_20261006/finished_at.txt
exit "$rc"
''')
with (r/'run.log').open('xb') as log:
 p=subprocess.Popen(['bash',str(script)],stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True,cwd=w/'entry')
identity=dict(time=datetime.datetime.now().astimezone().isoformat(),pid=p.pid,start_ticks=Path(f'/proc/{p.pid}/stat').read_text().split()[21],boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),command=['bash',str(script)],model='densetnt',seed=20261006,output=str(w/'ledger_densetnt_20261006'),gpu=os.environ['CUDA_VISIBLE_DEVICES'],numpy_target=os.environ['PYTHONPATH'])
(r/'launch.json').write_text(json.dumps(identity,indent=2));print(json.dumps(identity),flush=True)
PY
