set -u
# Read-only (12-11 evening, second call): the run_failed record and stderr tail of 08 a0002; the NAS archive records
# of the 07 terminal checkpoint and of 08 a0003 so far; names in the 07 replica folder. Writes nothing, sends no signal.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241
echo "== a0002 control listing"; ls -la --time-style=+%m-%d_%H:%M "$R/nas_s08_a0002" | head -n 40
/usr/bin/python3 -I -S -B - <<'PYEND'
import json
from pathlib import Path
R=Path('/home/thsxw/mtr_formal_241')
def events(rid):
    runs=sorted((R/'runs'/rid/'runs').iterdir())
    out=[]
    for run in runs:
        p=run/'run_events.jsonl'
        if p.is_file():
            for l in p.read_bytes().splitlines():
                try:out.append((run.name,json.loads(l)))
                except ValueError:pass
    return [r.name for r in runs],out
names,ev=events('cl829-mtr-womd-s20261008-a0002')
print('A0002_RUNS',names)
for run,e in ev:
    if e.get('kind')=='run_failed':
        print('A0002_RUN_FAILED',run,json.dumps({k:(str(v)[:600] if k=='message' else v) for k,v in e.items() if k in ('kind','type','message','completed_epochs','last_complete_checkpoint','observed_utc','time_utc')},sort_keys=True,default=str))
err=R/'f08a0002'/'s20261008'/'stderr.txt'
if err.is_file():
    tail=err.read_bytes()[-4000:].decode('utf8','replace').splitlines()
    hits=[l for l in tail if ('Error' in l or 'timed out' in l or 'out of memory' in l)]
    print('A0002_STDERR_HITS',json.dumps(hits[-8:],ensure_ascii=False))
else:print('A0002_STDERR_MISSING')
for rid,pat in (('cl829-mtr-womd-s20261007-a0008','epoch=040'),('cl829-mtr-womd-s20261008-a0003','')):
    names,ev=events(rid)
    rows=[e for _,e in ev if e.get('kind')=='nas_archive_complete' and pat in str(e.get('checkpoint',''))]
    print('NAS_ROWS',rid,len(rows))
    for e in rows[-2:]:
        print('NAS_ROW',rid,json.dumps({k:e.get(k) for k in ('checkpoint','checkpoint_replica','source_bytes','attempts','sha256','checkpoint_sha256','observed_utc')},sort_keys=True,default=str))
    if rows and pat:
        rep=Path(str(rows[-1].get('checkpoint_replica')))
        if rep.parent.is_dir():
            print('REPLICA_DIR',str(rep.parent),sorted(p.name for p in rep.parent.iterdir() if 'epoch=040' in p.name or 'tensor' in p.name)[:12])
PYEND
echo CL829_READ_END
