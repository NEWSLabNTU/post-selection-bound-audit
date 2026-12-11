from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records';R.mkdir(exist_ok=True)
label=sys.argv[1];script=Path(sys.argv[2]).resolve()
def hashes():
    files=set(C.glob('*.py'))|set(C.glob('*.ps1'))|{script}
    for name in ('start_controller.py','collect_completed.py','audit_scan.py','reconcile_local_completion.py','REHEARSAL_IDENTITY.json'):
        files.add(C.parent/name)
    return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
before=hashes()
with (R/(label+'.before.json')).open('x') as f:json.dump(dict(at=time.time(),scripts=before),f,indent=2)
with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
    process=subprocess.Popen([sys.executable,'-B',str(script)]+sys.argv[3:],stdout=out,stderr=err)
    print(json.dumps(dict(label=label,pid=process.pid)),flush=True)
    rc=process.wait()
after=hashes()
with (R/(label+'.after.json')).open('x') as f:json.dump(dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after),f,indent=2)
print(json.dumps(dict(label=label,rc=rc,scripts_unchanged=before==after)),flush=True)
if rc or before!=after:
    print((R/(label+'.stderr.txt')).read_text(encoding='utf-8',errors='replace')[-6000:])
    raise SystemExit(rc or 2)
print((R/(label+'.stdout.txt')).read_text(encoding='utf-8',errors='replace')[-3500:])
