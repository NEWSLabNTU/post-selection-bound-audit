"""Prepare immutable references, check local identities, stage/run saved remote check."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;P=C.parent;T=P.parent;R=C/'records'
I=json.loads((P/'REHEARSAL_IDENTITY.json').read_bytes());root=Path(I['task_root'])
cfg=json.loads((root/'amendment04/config.json').read_bytes())
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe';SCP=r'C:\Windows\System32\OpenSSH\scp.exe'
target=cfg['desktop']['target'];rd=I['remote_work']+'/engineering_rev07/'+C.name
common=['-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20']
def run(label,argv,timeout=60):
    with (R/(label+'.argv.json')).open('x',encoding='utf-8') as f:json.dump(argv,f)
    with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
        rc=subprocess.run(argv,stdout=out,stderr=err,timeout=timeout).returncode
    with (R/(label+'.exit.json')).open('x') as f:json.dump(dict(rc=rc,at=time.time()),f)
    if rc:raise RuntimeError(label+' rc='+str(rc))
    return (R/(label+'.stdout.txt')).read_text(encoding='utf-8-sig')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
checks=[]
def equal(name,actual,expected):
    checks.append(dict(name=name,actual=actual,expected=expected,match=actual==expected))
    print(json.dumps(checks[-1]),flush=True)
    if actual!=expected:raise ValueError(name)
equal('dispatch_sha',sha(T.parent/'cl507_cl286_rev07_resume/PROMPT_CL286_REV07_RESUME.md'),'f25367f042fa15767fc4c1f630a0b672890fd899c3f297e62daa83b44bb2e348')
equal('local_freeze_sha',sha(root/'CODE_FREEZE_CL286_AMENDMENT_04.md'),I['freeze_sha256'])
equal('local_bindings_sha',sha(root/'BINDINGS_CL286_TRUTH_v3.json'),I['bindings_sha256'])
equal('local_manifest_sha',sha(root/'amendment04/manifest.json'),I['manifest_sha256'])
manifest=json.loads((root/'amendment04/manifest.json').read_bytes())
for name,digest in sorted(manifest.items()):equal('local_member:'+name,sha(root/'amendment04'/name),digest)
equal('adapter_sha',sha(cfg['desktop']['ssh']),I['priority_adapter_sha256'])
equal('local_config_sha',sha(root/'amendment04/config.json'),I['rehearsal_config_sha256'])
prior=json.loads((P/'PROTECTION_BEFORE.json').read_bytes())
equal('formal_log_sha',sha(T.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'),prior['formal_log_sha256'])
equal('real_pending_names',sorted(p.name for p in (T/'access_log_pending').iterdir()),prior['real_pending_names'])
run('controller_inventory',['pwsh','-NoProfile','-File',str(C/'controller_inventory.ps1')])
snapshot=json.loads((P/'status_readonly_20261122T203109.json').read_bytes())
ref=dict(identity=I,manifest=manifest,facts=json.loads((P/'STATUS_READONLY_FACTS_20261122.json').read_bytes()),
         launch=snapshot['files']['launch.json']['value'],steps={k:snapshot['files'][k+'.json']['sha256'] for k in 'abcdefgh'},
         receipt_sha=json.loads((P/'STATUS_READONLY_ACK_20261122.json').read_bytes())['journal']['001_PREFLIGHT.receipt.json']['sha256'])
with (C/'reference.json').open('x',encoding='utf-8') as f:json.dump(ref,f,indent=2)
run('nvidia_first',[SSH,'-n','-T']+common+[target,'ionice -c2 -n7 nice -n19 nvidia-smi'])
run('create_helper_dir',[SSH,'-n','-T']+common+[target,'ionice -c2 -n7 nice -n19 mkdir -- '+rd])
for name in ('reference.json','remote_precheck.py'):
    run('stage_'+name.replace('.','_'),[SCP]+common+[str(C/name),target+':'+rd+'/'+name])
raw=run('remote_precheck',[SSH,'-n','-T']+common+[target,'ionice -c2 -n7 nice -n19 '+cfg['launch']['python']+' -B '+rd+'/remote_precheck.py'])
result=json.loads(raw);equal('remote_precheck_passed',result['passed'],True)
with (R/'PRECHECK_PASSED.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),local_checks=checks,remote=result,remote_helper_directory=rd),f,indent=2)
print(json.dumps(dict(passed=True,local_comparisons=len(checks),remote_comparisons=result['check_count'],deadline=result['deadline'],remote_pid=result['launch']['pid'])))
