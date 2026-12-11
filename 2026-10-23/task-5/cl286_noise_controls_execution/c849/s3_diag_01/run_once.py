from pathlib import Path
import subprocess,sys,json,hashlib,datetime
D=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin=dict(at=datetime.datetime.now().astimezone().isoformat(),executable=sys.executable,
         files={n:sha(D/n) for n in ('PLAN.md','diagnose.py','instrumentation.py','diagnostic.diff','before.json','run_once.py')})
with (D/'PIN_BEFORE.json').open('x') as f:json.dump(pin,f,indent=2)
with (D/'stdout.txt').open('xb') as out,(D/'stderr.txt').open('xb') as err:
    r=subprocess.run([sys.executable,'-B',str(D/'diagnose.py'),str(D/'case_01')],stdout=out,stderr=err)
with (D/'RETURN.json').open('x') as f:json.dump(dict(returncode=r.returncode),f)
print(json.dumps(dict(returncode=r.returncode)))
