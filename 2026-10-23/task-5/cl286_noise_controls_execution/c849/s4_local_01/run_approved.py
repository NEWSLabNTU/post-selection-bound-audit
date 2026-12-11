from pathlib import Path
import subprocess,sys,json,hashlib,datetime
D=Path(__file__).resolve().parent
pin=json.loads((D/'PIN.json').read_bytes())
for name,expected in pin['files'].items():
    actual=hashlib.sha256((D/name).read_bytes()).hexdigest()
    if actual!=expected:raise ValueError('pinned source mismatch: '+name)
if str(Path(sys.executable))!=pin['interpreter']:raise ValueError('interpreter mismatch')
with (D/'APPROVED_ENTRY.json').open('x') as f:json.dump(dict(at=datetime.datetime.now().astimezone().isoformat(),argv=sys.argv,executable=sys.executable,scope=str(D),note='Entry reached after tool-supported permission request; tool decision is recorded separately.'),f,indent=2)
with (D/'stdout.txt').open('xb') as out,(D/'stderr.txt').open('xb') as err:
    r=subprocess.run([sys.executable,'-B',str(D/'observe_full.py'),str(D/'case_01')],stdout=out,stderr=err)
with (D/'RETURN.json').open('x') as f:json.dump(dict(returncode=r.returncode),f)
print('local_unit_returncode',r.returncode)
