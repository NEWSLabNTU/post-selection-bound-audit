"""Record one CL558 preparation execution, without retry."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records';R.mkdir(exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
before={str(p):sha(p) for p in (Path(__file__),C/'prepare_cl558.py')}
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
save('preparation.before.json',dict(at=time.time(),scripts=before));rc=1
try:
    with (R/'preparation.stdout.txt').open('xb') as out,(R/'preparation.stderr.txt').open('xb') as err:
        rc=subprocess.run([sys.executable,'-B',str(C/'prepare_cl558.py')],stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW).returncode
finally:
    after={p:sha(Path(p)) for p in before};save('preparation.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after))
print(json.dumps(dict(rc=rc,unchanged=before==after)))
raise SystemExit(rc)
