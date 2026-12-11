"""Local supervisor: immutable raw stdout/stderr and script hashes before/after."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
P=argparse.ArgumentParser();P.add_argument('--label',required=True);P.add_argument('--script',type=Path,required=True);P.add_argument('extra',nargs=argparse.REMAINDER);a=P.parse_args()
C=Path(__file__).resolve().parent;R=C/'records';assert a.script.resolve().is_relative_to(C.resolve())
assert a.label and all(c.isalnum() or c in '_-' for c in a.label)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=[Path(__file__),a.script];before={str(p):sha(p) for p in files}
def save(n,v):
    with (R/(a.label+n)).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
args=a.extra[1:] if a.extra[:1]==['--'] else a.extra
argv=[sys.executable,'-B',str(a.script)]+args;save('.supervisor.before.json',dict(at=time.time(),scripts=before,argv=argv));rc=1
try:
    with (R/(a.label+'.supervisor.stdout.txt')).open('xb') as out,(R/(a.label+'.supervisor.stderr.txt')).open('xb') as err:
        done=subprocess.run(argv,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW);rc=done.returncode
finally:
    after={str(p):sha(p) for p in files};save('.supervisor.after.json',dict(at=time.time(),scripts=after,unchanged=before==after,rc=rc));assert before==after
print(json.dumps(dict(label=a.label,rc=rc,stdout=str(R/(a.label+'.supervisor.stdout.txt')),stderr=str(R/(a.label+'.supervisor.stderr.txt')))),flush=True)
raise SystemExit(rc)
