"""Run a saved script once, retaining immutable raw output and script digests."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent
R=C/'records';R.mkdir(exist_ok=True)
label=sys.argv[1]; script=Path(sys.argv[2]).resolve()
def hashes():
    paths=set(C.glob('*.py'))|set(C.glob('*.ps1'))|{script}
    return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}
before=hashes()
with (R/(label+'.before.json')).open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),scripts=before),f,indent=2)
argv=[sys.executable,'-B',str(script)]+sys.argv[3:]
with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
    proc=subprocess.Popen(argv,stdout=out,stderr=err)
    print(json.dumps(dict(label=label,pid=proc.pid,argv=argv)),flush=True)
    rc=proc.wait()
after=hashes()
with (R/(label+'.after.json')).open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after),f,indent=2)
print(json.dumps(dict(label=label,rc=rc,scripts_unchanged=before==after)),flush=True)
if rc or before!=after:
    print((R/(label+'.stderr.txt')).read_text(encoding='utf-8',errors='replace')[-6000:])
    raise SystemExit(rc or 2)
print((R/(label+'.stdout.txt')).read_text(encoding='utf-8',errors='replace')[-3000:])
