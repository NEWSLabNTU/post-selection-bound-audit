from pathlib import Path
import ctypes,hashlib,json,datetime
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent;P=B/'amendment04_revision09_cl579a_n_r2c';F=B.parent/'cl579e_cl286_n_longpath'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
def check(name,observed,expected):
 row=dict(name=name,observed=observed,expected=expected);rows.append(row);print(json.dumps(row),flush=True)
 if observed!=expected:raise ValueError(name)
def save(name,obj):
 with (R/name).open('x',encoding='utf-8') as f:json.dump(obj,f,indent=2)
before=sha(Path(__file__));save('cl579e_check.before.json',dict(sha256=before));ok=False
try:
 expected='2446eae915110c0f6be34ffa48cf65a8f659fffc3ae64e2a25a820a3717b1d62'
 check('ruling',sha(F/'RULING_CL286_N_LONGPATH_RESUME.md'),expected)
 receipt=(F/'CLAIMS_RULING_CL286_N_LONGPATH_RESUME.txt').read_text(encoding='utf-8')
 check('receipt last line',receipt.strip().splitlines()[-1],'RESULT: PASS')
 check('receipt sha',receipt.split('draft sha256 after fill: ')[1].splitlines()[0],expected)
 check('prior report',sha(B/'REPORT_CL286_CL579D_LAUNCH_STOP.md'),'afddf49ecbf50da385c8385dc6ac6d451e31de8dbe913866e5c799e1e28218ab')
 check('stop count',len(list((P/'n_resume_records_cl579a').glob('invocation_*/STOP_*.json'))),1)
 check('stage count',len(list((P/'n_resume_records_cl579a/stages').iterdir())),0)
 check('driver',sha(P/'p14_native_driver.py'),'08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9')
 enabled=ctypes.windll.ntdll.RtlAreLongPathsEnabled();check('RtlAreLongPathsEnabled',enabled,1)
 target=C/'cl579e_longpath_probe'/('a'*90)/('b'*90)/'retained_probe.txt'
 check('path exceeds 300',len(str(target))>300,True);target.parent.mkdir(parents=True)
 body=b'CL579e retained long-path proof\n'
 with target.open('xb') as f:f.write(body)
 check('readback',target.read_bytes().hex(),body.hex())
 approval=P/'APPROVAL_N_R2C_01.json';a=json.loads(approval.read_bytes());now=datetime.datetime.now(datetime.timezone.utc)
 check('window still valid',now<datetime.datetime.fromisoformat(a['expires_at_utc']),True)
 save('cl579e_ready.json',dict(at=now.isoformat(),approval_sha256=sha(approval),probe=str(target),probe_chars=len(str(target)),probe_sha256=sha(target)));ok=True
finally:save('cl579e_check.after.json',dict(passed=ok,checks=rows,script_sha256=sha(Path(__file__)),unchanged=sha(Path(__file__))==before))
