from pathlib import Path
import hashlib,json,datetime,subprocess,sys
C=Path(__file__).resolve().parent;R=C/'records';P=C.parent/'amendment04_revision09_cl579a_n_r2c'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,v):
 with (R/name).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
ready=json.loads((R/'cl579e_ready.json').read_bytes());approval=P/'APPROVAL_N_R2C_01.json'
assert sha(approval)==ready['approval_sha256']
assert sha(P/'p14_native_driver.py')=='08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9'
argv=[sys.executable,'-B',str(P/'p14_native_driver.py'),'--approval',str(approval),'--resume']
save('cl579e_resume.before.json',dict(argv=argv,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),script_sha256=sha(Path(__file__)),approval_sha256=sha(approval)))
with (R/'cl579e_resume.stdout.txt').open('xb') as out,(R/'cl579e_resume.stderr.txt').open('xb') as err:
 result=subprocess.run(argv,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
save('cl579e_resume.after.json',dict(rc=result.returncode,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),script_sha256=sha(Path(__file__)),approval_sha256=sha(approval)))
print(json.dumps(dict(rc=result.returncode)));raise SystemExit(result.returncode)
