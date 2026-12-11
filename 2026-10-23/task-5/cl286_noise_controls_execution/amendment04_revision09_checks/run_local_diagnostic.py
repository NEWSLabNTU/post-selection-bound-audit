"""Retain local runtime raw output and the WSL permission incident, no test verdict."""
from pathlib import Path
import hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(name,value):
 with (R/name).open('x',encoding='utf-8') as stream:json.dump(value,stream,indent=2)
paths=(Path(__file__),C/'local_environment.py')
before={str(path):sha(path) for path in paths}
save('local_environment.before.json',dict(at=time.time(),scripts=before))
save('WSL_PERMISSION_INCIDENT.json',dict(first_command="Get-Command wsl.exe -ErrorAction SilentlyContinue | Select-Object Source; wsl.exe --list --quiet",first_exit=1,first_reported_code='Wsl/E_ACCESSDENIED',first_tool_chunk='99d498',approved_same_command_exit=0,approved_same_command_raw_text='Ubuntu-22.04 (UTF-16LE)',approved_tool_chunk='d5c6d2',cause='The identical read-only query was denied inside the sandbox and succeeded with approved escalation; permission-context cause inferred from this difference. No parameters or system settings changed. Exact first/second tool outputs retained in this chat log.',no_distribution_started_by_list=True))
argv=[r'C:\Windows\System32\wsl.exe','-d','Ubuntu-22.04','--exec','/usr/bin/python3','-B','/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_checks/local_environment.py']
save('local_environment.argv.json',argv)
with (R/'local_environment.stdout.txt').open('xb') as out,(R/'local_environment.stderr.txt').open('xb') as err:
 result=subprocess.run(argv,stdout=out,stderr=err,timeout=60)
after={str(path):sha(path) for path in paths}
save('local_environment.after.json',dict(at=time.time(),rc=result.returncode,scripts=after,unchanged=before==after))
print((R/'local_environment.stdout.txt').read_text(encoding='utf-8',errors='replace'))
print((R/'local_environment.stderr.txt').read_text(encoding='utf-8',errors='replace'))
raise SystemExit(result.returncode)
