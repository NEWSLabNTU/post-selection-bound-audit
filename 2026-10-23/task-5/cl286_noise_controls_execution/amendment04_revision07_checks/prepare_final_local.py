"""Refresh only the unlaunched disposable root03/r242 candidate; retain old bytes."""
from pathlib import Path
import hashlib
import json
import subprocess

C=Path(__file__).resolve().parent
BASE=C.parent
LOCAL=Path('D:/Codex/r242/cl286_noise_controls_execution')
ADAPTER=LOCAL.parent/'priority_ssh.exe'
IDENTITY=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def put(path,value):path.write_bytes((json.dumps(value,sort_keys=True,indent=2)+'\n').encode())

assert not (LOCAL/'preflight_runs').exists(), 'final candidate must not have a prior run'
assert sha(ADAPTER)=='0176ecd450384a19a5addfb3a06b872ff8bbf88a7a094b4512bcdaf891d27590'
names=['amendment04/cl286_preflight.py','amendment04/manifest.json','CODE_FREEZE_CL286_AMENDMENT_04.md','BINDINGS_CL286_TRUTH_v3.json']
before={name:sha(LOCAL/name) for name in names}
assert before['amendment04/cl286_preflight.py']=='c32427575cedf1a6be174ee457479f5f723099e7dfa8e0cce1fbd5494b642c3a'
backup=LOCAL/'rev07_previous_package'
backup.mkdir(exist_ok=False)
for name in names:
    dest=backup/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes((LOCAL/name).read_bytes())
(C/'REHEARSAL_IDENTITY.before_rev07.json').write_bytes((C/'REHEARSAL_IDENTITY.json').read_bytes())
adapter_old=ADAPTER.with_name('priority_ssh.before_rev07.exe')
assert not adapter_old.exists()
adapter_old.write_bytes(ADAPTER.read_bytes())
new_adapter=ADAPTER.with_name('priority_ssh.rev07.exe')
assert not new_adapter.exists()
compile_run=subprocess.run([r'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe','/nologo','/target:exe','/out:'+str(new_adapter),str(C/'PrioritySsh.cs')],capture_output=True)
(C/'priority_ssh_compile.stdout.txt').write_bytes(compile_run.stdout)
(C/'priority_ssh_compile.stderr.txt').write_bytes(compile_run.stderr)
assert compile_run.returncode==0,compile_run.stderr
ADAPTER.write_bytes(new_adapter.read_bytes())
pkg=LOCAL/'amendment04'
(pkg/'cl286_preflight.py').write_bytes((BASE/'amendment04/cl286_preflight.py').read_bytes())
manifest={p.relative_to(pkg).as_posix():sha(p) for p in pkg.rglob('*') if p.is_file() and p.name!='manifest.json'}
put(pkg/'manifest.json',manifest)
freeze_identity=dict(manifest_sha256=sha(pkg/'manifest.json'),package_sha256=sha(LOCAL/'amendment04_deploy.tar'),synthetic_rehearsal=True)
(LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md').write_bytes(('# Unfrozen candidate rehearsal identity only\n\n```json\n'+json.dumps(freeze_identity)+'\n```\n').encode())
bindings=json.loads((LOCAL/'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
bindings['freeze_sha256']=sha(LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md')
put(LOCAL/'BINDINGS_CL286_TRUTH_v3.json',bindings)
assert sha(pkg/'config.json')==IDENTITY['rehearsal_config_sha256']
IDENTITY.update(freeze_sha256=bindings['freeze_sha256'],bindings_sha256=sha(LOCAL/'BINDINGS_CL286_TRUTH_v3.json'),
                manifest_sha256=sha(pkg/'manifest.json'),priority_adapter_sha256=sha(ADAPTER),
                long_process_priority='nice19/BE7',revision='07',required_runs=1)
put(C/'REHEARSAL_IDENTITY.json',IDENTITY)
after={name:sha(LOCAL/name) for name in names}
put(C/'STAGING_UPDATE_MEMBERS.json',{name:dict(before=before[name],after=after[name]) for name in names})
log=Path(IDENTITY['derived_log'])
pending=LOCAL/'access_log_pending'
assert sha(log)=='17cdd0cb6a0513e22fea101d31ab3b22be3ce7cb77ab1d72ca07c4574aa91d95'
assert not pending.exists() or not any(pending.rglob('*'))
put(C/'LOCAL_FINAL_PREPARATION.json',dict(members={name:dict(before=before[name],after=after[name]) for name in names},
    adapter_before=sha(adapter_old),adapter_after=sha(ADAPTER),source_before=sha(C/'PrioritySsh.before_rev07.cs'),
    source_after=sha(C/'PrioritySsh.cs'),derived_log=str(log),derived_pending=IDENTITY['derived_pending'],
    synthetic_log_sha256=sha(log),pending_empty=True,config_unchanged=True,unlaunched=True))
print(json.dumps(dict(freeze_sha256=IDENTITY['freeze_sha256'],bindings_sha256=IDENTITY['bindings_sha256'],manifest_sha256=IDENTITY['manifest_sha256'],adapter_sha256=IDENTITY['priority_adapter_sha256'],changed_members=len(names))))
