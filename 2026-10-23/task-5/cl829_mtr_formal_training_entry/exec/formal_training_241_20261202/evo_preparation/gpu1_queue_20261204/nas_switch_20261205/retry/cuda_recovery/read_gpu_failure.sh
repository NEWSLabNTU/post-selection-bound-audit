set -euo pipefail
date -Iseconds
nvidia-smi -i GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 -q
/usr/bin/python3 -I -S -B - <<'CL829_CUDA_FAILURE'
import hashlib,json,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
out=root/'runs/cl829-mtr-womd-s20261006-a0006'
run=out/'runs/0db085208ca4442189d7019a65b3b3b6'
events=[json.loads(l) for l in (run/'run_events.jsonl').read_bytes().splitlines()]
files={}
for name,p in [('events',run/'run_events.jsonl'),('stderr',root/'formal_training_nas_retry_20261205/s20261006/stderr.txt'),('lineage',out/'RUN_LINEAGE.jsonl')]:
    files[name]={'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
log=subprocess.run(['/usr/bin/journalctl','-k','--since','2026-12-05 13:15:00','--until','2026-12-05 13:29:00','--no-pager','-n','100'],capture_output=True,text=True,timeout=15)
relevant=[l for l in log.stdout.splitlines() if any(s in l.lower() for s in ('nvrm','xid','nvidia','oom','out of memory','gpu','pcie','aer:'))]
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'events':[e for e in events if e.get('kind') in ('exception','run_failed','gpu_memory_peak')],
 'archive_events':[e for e in events if e.get('kind','').startswith('nas_')],
 'source_local_checkpoints':[p.name for p in (out/'checkpoints').glob('*')],
 'files':files,'kernel_log_exit':log.returncode,'kernel_log_relevant':relevant,
 'kernel_log_access_message':log.stderr[-2000:],'kernel_log_lines_returned':len(log.stdout.splitlines())}
print('CL829_CUDA_FAILURE',json.dumps(result,sort_keys=True))
CL829_CUDA_FAILURE
