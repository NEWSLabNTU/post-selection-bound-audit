"""CL579d section 4: resume original approval after user reboot and SSH recovery."""
from pathlib import Path
import hashlib,json,datetime,subprocess,sys,ctypes
C=Path(__file__).resolve().parent;R=C/'records/reboot_resume_08';R.mkdir()
P=C.parent/'amendment04_revision09_cl579a_n_r2c'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def check(n,actual,expected):
 save(n+'.json',dict(observed=actual,expected=expected));assert actual==expected,n
save('identity.before.json',dict(sha256=sha(Path(__file__))))
check('driver_sha',sha(P/'p14_native_driver.py'),'08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9')
approval=P/'APPROVAL_N_R2C_01.json'
check('approval_sha',sha(approval),'7fe5509473dea76e86d5a3dd4b400cb5b475bbedb284c35c79f05ff593c86607')
check('longpaths',ctypes.windll.ntdll.RtlAreLongPathsEnabled(),1)
inv=max((P/'n_resume_records_cl579a').glob('invocation_*'),key=lambda p:p.stat().st_mtime)
check('latest_invocation_stop_files',[str(p) for p in inv.glob('STOP_*.json')],[])
check('latest_invocation_incomplete_files',[str(p) for p in inv.rglob('incomplete_records_*.json')],[])
cmd="Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(python|pythonw)\\.exe$' -and ($_.CommandLine -like '*p14_native_driver.py*' -or $_.CommandLine -like '*cl579e_resume.py*') } | Select-Object ProcessId,CommandLine | ConvertTo-Json"
q=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',cmd],capture_output=True,timeout=30,creationflags=subprocess.CREATE_NO_WINDOW)
save('desktop_processes.json',dict(rc=q.returncode,stdout=q.stdout.decode('utf-8','replace'),stderr=q.stderr.decode('utf-8','replace')))
check('desktop_inventory_rc',q.returncode,0);check('existing_drivers',q.stdout.strip().decode('utf-8','replace'),'')
argv=[sys.executable,'-B',str(P/'p14_native_driver.py'),'--approval',str(approval),'--resume']
save('resume.before.json',dict(argv=argv,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),approval_sha256=sha(approval),script_sha256=sha(Path(__file__))))
print('Preflight passed; resuming existing run with original approval.',flush=True)
with (R/'resume.stdout.txt').open('xb') as out,(R/'resume.stderr.txt').open('xb') as err:
 result=subprocess.run(argv,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
save('resume.after.json',dict(rc=result.returncode,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),script_sha256=sha(Path(__file__)),approval_sha256=sha(approval)))
print(json.dumps(dict(rc=result.returncode)),flush=True)
raise SystemExit(result.returncode)
