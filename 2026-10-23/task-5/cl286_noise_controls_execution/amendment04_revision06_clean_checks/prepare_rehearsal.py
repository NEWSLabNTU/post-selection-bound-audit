from pathlib import Path
import hashlib,json,os,shutil,subprocess
C=Path(__file__).resolve().parent
T=C.parent
ROOT=Path('D:/Codex/r242')
LOCAL=ROOT/'cl286_noise_controls_execution'
REMOTE='/home/thsxw/cl131/cl286_rehearsal241_03'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,value): p.write_bytes((json.dumps(value,sort_keys=True,indent=2)+'\n').encode())
ROOT.mkdir(exist_ok=False)
LOCAL.mkdir(parents=True)
adapter=ROOT/'priority_ssh.exe'
compiled=subprocess.run([r'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe','/nologo','/target:exe','/out:'+str(adapter),str(C/'PrioritySsh.cs')],capture_output=True)
(C/'priority_ssh_compile.stdout.txt').write_bytes(compiled.stdout)
(C/'priority_ssh_compile.stderr.txt').write_bytes(compiled.stderr)
assert compiled.returncode==0,compiled.stderr
pkg=LOCAL/'amendment04';pkg.mkdir()
for source in (T/'amendment04').rglob('*'):
    rel=source.relative_to(T/'amendment04')
    if source.is_file() and rel.parts[0] not in ('tests','__pycache__') and source.name!='manifest.json' and source.suffix!='.pyc':
        dest=pkg/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest)
cfg=json.loads((pkg/'config.json').read_bytes())
old_cfg=json.loads(json.dumps(cfg))
cfg['launch']['work']=REMOTE
cfg['desktop']['ssh']=str(adapter)
authority_dir=LOCAL/'amendment04_authority';authority_dir.mkdir()
for authority in cfg['access_authorities'][-2:]:
    filename=Path(authority['path']).name
    source=T/'amendment04_authority'/filename
    assert sha(source)==authority['sha256']
    shutil.copyfile(source,authority_dir/filename)
    authority['path']=REMOTE+'/amendment04_authority/'+filename
put(pkg/'config.json',cfg)
manifest={p.relative_to(pkg).as_posix():sha(p) for p in pkg.rglob('*') if p.is_file()}
put(pkg/'manifest.json',manifest)
(LOCAL/'amendment04_deploy.tar').write_bytes(b'SYNTHETIC IDENTITY ONLY; NOT A TAR OR FORMAL RELEASE; NEVER EXTRACTED\n')
identity=dict(manifest_sha256=sha(pkg/'manifest.json'),package_sha256=sha(LOCAL/'amendment04_deploy.tar'),synthetic_rehearsal=True)
(LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md').write_bytes(('# Unfrozen candidate rehearsal identity only\n\n```json\n'+json.dumps(identity)+'\n```\n').encode())
bindings=json.loads((T/'BINDINGS_CL286_TRUTH_v2.json').read_bytes())
bindings['freeze_sha256']=sha(LOCAL/'CODE_FREEZE_CL286_AMENDMENT_04.md')
for key,authority in zip(('authority_amendment04_dispatch','authority_amendment04_transport'),cfg['access_authorities'][-2:]):
    bindings['files'][key]=dict(path=authority['path'],sha256=authority['sha256'])
put(LOCAL/'BINDINGS_CL286_TRUTH_v3.json',bindings)
log=LOCAL.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
log.parent.mkdir()
log.write_bytes('## \u7b2c 0 \u6761 (disposable synthetic baseline)\n'.encode('utf-8'))
key=hashlib.sha256(os.path.normcase(str(log.resolve())).encode()).hexdigest()[:16]
derived=dict(controller=str(pkg/'cl286_controller.py'),task_root=str(LOCAL),
             derived_log=str(log),derived_pending=str(LOCAL/'access_log_pending'/key),
             remote_work=REMOTE,remote_package=REMOTE+'/amendment04',
             freeze_sha256=bindings['freeze_sha256'],bindings_sha256=sha(LOCAL/'BINDINGS_CL286_TRUTH_v3.json'),
             manifest_sha256=sha(pkg/'manifest.json'),rehearsal_config_sha256=sha(pkg/'config.json'),
             priority_adapter_sha256=sha(adapter),config_changes={
                 'launch.work':dict(before=old_cfg['launch']['work'],after=cfg['launch']['work']),
                 'desktop.ssh':dict(before=old_cfg['desktop']['ssh'],after=cfg['desktop']['ssh']),
                 'access_authorities_last_two':dict(before=old_cfg['access_authorities'][-2:],after=cfg['access_authorities'][-2:])},
             formal_log_addressed=False,real_pending_addressed=False)
assert Path(derived['derived_log']).is_relative_to(ROOT)
assert Path(derived['derived_pending']).is_relative_to(ROOT)
put(C/'REHEARSAL_IDENTITY.json',derived)
put(C/'UPLOAD_MEMBERS.json',{p.relative_to(LOCAL).as_posix():sha(p) for p in LOCAL.rglob('*') if p.is_file()})
print(json.dumps(derived))
