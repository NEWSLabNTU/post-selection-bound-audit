from pathlib import Path
import hashlib,json,os,shlex,shutil,subprocess
C=Path(__file__).resolve().parent;T=C.parent
old=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
LOCAL=Path(old['task_root']);REMOTE=old['remote_work']
cfg=json.loads((LOCAL/'amendment04/config.json').read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,v):p.write_bytes((json.dumps(v,sort_keys=True,indent=2)+'\n').encode())
names=['amendment04/config.json','amendment04/manifest.json','CODE_FREEZE_CL286_AMENDMENT_04.md','BINDINGS_CL286_TRUTH_v3.json']
history=C/'initial_rehearsal_identity';history.mkdir()
for name in names:
    dest=history/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(LOCAL/name,dest)
put(history/'REHEARSAL_IDENTITY.json',old)
authority=LOCAL/'amendment04_authority';authority.mkdir()
for item in cfg['access_authorities'][-2:]:
    basename=Path(item['path']).name
    source=T/'amendment04_authority'/basename
    assert sha(source)==item['sha256']
    shutil.copyfile(source,authority/basename)
    item['path']=REMOTE+'/amendment04_authority/'+basename
put(LOCAL/'amendment04/config.json',cfg)
manifest={p.relative_to(LOCAL/'amendment04').as_posix():sha(p) for p in (LOCAL/'amendment04').rglob('*') if p.is_file() and p.name!='manifest.json'}
put(LOCAL/'amendment04/manifest.json',manifest)
identity=dict(manifest_sha256=sha(LOCAL/'amendment04/manifest.json'),package_sha256=sha(LOCAL/'amendment04_deploy.tar'),synthetic_rehearsal=True)
(LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md').write_bytes(('# Unfrozen candidate rehearsal identity only\n\n```json\n'+json.dumps(identity)+'\n```\n').encode())
bindings=json.loads((LOCAL/'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
bindings['freeze_sha256']=sha(LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md')
for key,item in zip(('authority_amendment04_dispatch','authority_amendment04_transport'),cfg['access_authorities'][-2:]):
    bindings['files'][key]=dict(path=item['path'],sha256=item['sha256'])
put(LOCAL/'BINDINGS_CL286_TRUTH_v3.json',bindings)
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-n','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target']]
script="from pathlib import Path;import shutil,json;p=Path("+repr(REMOTE)+");h=p/'identity_history/initial';h.mkdir(parents=True);names="+repr(names)+";[(h/n).parent.mkdir(parents=True,exist_ok=True) for n in names];[shutil.copyfile(p/n,h/n) for n in names];print('initial identity archived; no files deleted')"
r=subprocess.run(ssh+[shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',script])],capture_output=True,timeout=60)
(C/'241_archive_initial.stdout.txt').write_bytes(r.stdout);(C/'241_archive_initial.stderr.txt').write_bytes(r.stderr)
assert r.returncode==0,r.stderr
for files,destination in (([LOCAL/'amendment04/config.json',LOCAL/'amendment04/manifest.json'],REMOTE+'/amendment04/'),
    ([LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md',LOCAL/'BINDINGS_CL286_TRUTH_v3.json',authority],REMOTE+'/')):
    args=[r'C:\Windows\System32\OpenSSH\scp.exe','-B','-r','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes']+[str(p) for p in files]+[cfg['desktop']['target']+':'+destination]
    r=subprocess.run(args,capture_output=True,timeout=90)
    assert r.returncode==0,r.stderr
new=dict(old)
new.update(controller='\\\\?\\'+str(LOCAL/'amendment04/cl286_controller.py'),
           controller_physical_path=str(LOCAL/'amendment04/cl286_controller.py'),
           freeze_sha256=bindings['freeze_sha256'],bindings_sha256=sha(LOCAL/'BINDINGS_CL286_TRUTH_v3.json'),
           manifest_sha256=sha(LOCAL/'amendment04/manifest.json'),rehearsal_config_sha256=sha(LOCAL/'amendment04/config.json'),
           priority_adapter_sha256=sha(LOCAL.parents[1]/'priority_ssh.exe'))
extended=Path('\\\\?\\'+str(LOCAL))
log=extended.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
key=hashlib.sha256(os.path.normcase(str(log.resolve())).encode()).hexdigest()[:16]
new.update(derived_log=str(log),derived_pending=str(extended/'access_log_pending'/key),
           long_path_spelling=True,physical_log_path=old['derived_log'],initial_identity_retained=str(history))
new['config_changes']['access_authorities[-2:].path']='Rebound only two copied authority documents to disposable remote directory; SHAs unchanged'
put(C/'REHEARSAL_IDENTITY.json',new)
put(C/'FIXTURE_REPAIRS.json',dict(log_number='synthetic entry 0 added before any remote run',
    adapter='stdout/stderr now copied asynchronously from real OpenSSH; no simulated responses',
    initial_remote_run='20261120T173319-1795167199074309000',
    initial_remote_failure='missing amendment04_authority in production location; copied/rebound reviewed documents within rehearsal only',
    attach_path='same physical requested Windows path, now extended-length prefix; no production code or registry edits',
    production_source_changes=False,remote_deleted_files=0))
print(json.dumps(new))
