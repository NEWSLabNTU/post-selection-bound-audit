"""Record final local assembly; candidate and remote work are already complete."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(path,value):
    with path.open('x',encoding='utf-8') as stream:json.dump(value,stream,indent=2)
paths=sorted(C.glob('*.py'))+[C/'REPORT_REV08_NOTES.md']
before={str(path):sha(path) for path in paths}
save(R/'rev08_delivery.before.json',dict(at=time.time(),files=before))
with (R/'rev08_delivery.stdout.txt').open('xb') as out,(R/'rev08_delivery.stderr.txt').open('xb') as err:
    rc=subprocess.run([sys.executable,'-B',str(C/'finalize_rev08.py')],stdout=out,stderr=err).returncode
after={str(path):sha(path) for path in paths}
save(R/'rev08_delivery.after.json',dict(at=time.time(),rc=rc,files=after,unchanged=before==after))
print(json.dumps(dict(rc=rc,scripts_unchanged=before==after)))
if rc or before!=after:
    print((R/'rev08_delivery.stderr.txt').read_text(encoding='utf-8',errors='replace'))
    raise SystemExit(rc or 2)
print((R/'rev08_delivery.stdout.txt').read_text(encoding='utf-8'))
print(json.dumps(dict(records={name:sha(R/name) for name in ('rev08_delivery.before.json','rev08_delivery.after.json')})))
