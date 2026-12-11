nvidia-smi -i 1 --query-gpu=uuid,memory.used,utilization.gpu --format=csv || exit $?
python3 -I -S -B - <<'PY'
import os,json,hashlib
from datetime import datetime,timezone
from pathlib import Path
n='cl829-mtr-nuplan-s20261006-a0001'
root=Path('/tmp3/thsxw_mtr_formal')
j=root/'control/cl829-mtr-nuplan-s20261006'/('runner-'+n)
out=root/'runs'/n
nas=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006')
t=json.loads((j/'training.json').read_bytes())
proc=Path('/proc')/str(t['pid'])
try:
 stat=(proc/'stat').read_text().rsplit(')',1)[1].split()
 live=stat[0]!='Z' and stat[19]==t['start_ticks'] and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==t['boot_id']
except FileNotFoundError:live=False
err=(j/'stderr.log').read_bytes()
tmp=None
if live:
 tmp=next((x[7:].decode() for x in (proc/'environ').read_bytes().split(b'\0') if x.startswith(b'TMPDIR=')),None)
lineage=out/'RUN_LINEAGE.jsonl'
rows=[json.loads(x) for x in lineage.read_bytes().splitlines()] if lineage.is_file() else []
result=dict(time=datetime.now(timezone.utc).isoformat(),pid=t['pid'],same_child_live=live,tmpdir=tmp,tmpdir_bytes=len(os.fsencode(tmp)) if tmp else None,error_count=err.count(b'OSError: AF_UNIX path too long'),stderr_sha256=hashlib.sha256(err).hexdigest(),stderr_bytes=len(err),completed_epochs=[x['epoch'] for x in rows if x.get('kind')=='checkpoint_complete'],step_log_bytes={str(p):p.stat().st_size for p in out.glob('runs/*/step_log_rank0.jsonl')},terminal=(j/'terminal.json').read_text() if (j/'terminal.json').is_file() else None,source_checkpoints=[str(p) for p in (out/'checkpoints').glob('*')],nas_files=[p.name for p in nas.iterdir()],lineage=rows,runner=json.loads((j/'runner.json').read_bytes()),training=t,admission=json.loads((j/'admission.json').read_bytes()))
print(json.dumps(result))
print('STDERR_ORIGINAL_BEGIN')
print(err.decode('utf8','replace'))
print('STDERR_ORIGINAL_END')
PY
