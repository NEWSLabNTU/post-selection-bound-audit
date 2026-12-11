# -*- coding: utf-8 -*-
"""Explicitly authorized disposable metadata exercise, never the production release."""
import test_support as TS
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import cl286_truth as TR
import cl286_controller as CT
root=Path(sys.argv[1]).resolve()
assert root.is_relative_to((TS.TASK/'amendment04_work').resolve())
root.mkdir(parents=True,exist_ok=False);task=root/'disposable';test=task/'amendment04/tests';test.mkdir(parents=True)
checks=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,value):p.write_bytes((json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())
def eq(name,a,b):
    checks.append(dict(case='revision02 disposable release',name=name,actual=a,expected=b,ok=a==b));assert a==b,name
for name in ('release_revision01.py','verify_release_revision01.py'):
    shutil.copyfile(Path(__file__).with_name(name),test/name)
    eq('copied exact '+name,sha(test/name),sha(Path(__file__).with_name(name)))
authority=task/'amendment04_authority';authority.mkdir()
rows=[]
for name in ('dispatch.md','transport.md'):
    p=authority/name;p.write_bytes(b'EXPLICIT SYNTHETIC SOURCE METADATA ONLY\n')
    rows.append(dict(path='/synthetic-authority/'+name,sha256=sha(p)))
put(task/'amendment04/config.json',dict(access_authorities=rows))
(task/'amendment04/synthetic_metadata.txt').write_bytes(b'No production source, no real inputs, no executable payload.\n')
snapshot=dict(deployed_sources={p.relative_to(task).as_posix():sha(p) for p in task.rglob('*') if p.is_file() and 'tests' not in p.parts},
              builder_script_sha256=sha(test/'release_revision01.py'),verifier_script_sha256=sha(test/'verify_release_revision01.py'))
put(task/'snapshot.json',snapshot)
approval=dict(approved=True,approved_by='SYNTHETIC APPROVER / no production authority',builder='SYNTHETIC BUILDER',reviewer='SYNTHETIC VERIFIER',
              signed_at='2026-01-01T00:00:00+00:00',review_reference='CL401 disposable metadata exercise only',
              source_snapshot_sha256=sha(task/'snapshot.json'),builder_script_sha256=snapshot['builder_script_sha256'],verifier_script_sha256=snapshot['verifier_script_sha256'])
put(task/'approval.json',approval);put(task/'v2.json',dict(freeze_sha256='0'*64,files={},synthetic=True,immutable_data={'never_read':True}))
common=['--approval',str(task/'approval.json'),'--approval-sha',sha(task/'approval.json'),'--snapshot',str(task/'snapshot.json'),
        '--snapshot-sha',sha(task/'snapshot.json'),'--v2',str(task/'v2.json'),'--v2-sha',sha(task/'v2.json')]
commands=[]
def run(script,args,label):
    argv=[sys.executable,'-B',str(test/script)]+args
    p=subprocess.run(argv,capture_output=True)
    (root/(label+'.stdout')).write_bytes(p.stdout);(root/(label+'.stderr')).write_bytes(p.stderr)
    commands.append(dict(label=label,argv=argv,rc=p.returncode))
    return p.returncode
before=datetime.now(timezone.utc);release=task/'synthetic_release'
eq('actual builder succeeds',run('release_revision01.py',common+['--output',str(release)],'builder'),0)
after=datetime.now(timezone.utc)
verify=common+['--release',str(release)]
eq('independent verifier pinned approval succeeds',run('verify_release_revision01.py',verify+['--extract-new',str(task/'extracted'),'--tree',str(task/'extracted')],'verifier'),0)
freeze=release/'CODE_FREEZE_CL286_AMENDMENT_04.md';body=freeze.read_bytes();text=body.decode()
value=json.loads(text.split('\n```json\n')[1].split('\n```')[0])
actual=TR.freeze_time(freeze)
eq('production freeze_time reads actual signed_at',actual,value['signed_at'])
eq('production freeze_time never returns fallback',actual=='synthetic / see signed record',False)
eq('generation time is inside observed real build interval',before<=datetime.fromisoformat(actual)<=after,True)
eq('approval time remains a separate field',value['source_approved_at'],approval['signed_at'])
eq('approval time is not freeze generation time',value['signed_at']==value['source_approved_at'],False)
from transport04 import receipt
# This calls the original production receipt formatter; no signature/schema modification.
rendered=CT.receipt_text(dict(receipt(),freeze_signed_at=actual))
eq('production receipt contains real timestamp',actual in rendered,True)
eq('production receipt has no synthetic fallback','synthetic / see signed record' in rendered,False)
for field in ('approved_by','builder','reviewer','review_reference','approval_sha256','source_snapshot_sha256','builder_script_sha256','verifier_script_sha256','source_approved_at'):
    changed=dict(value);changed[field]='unapproved synthetic tamper'
    freeze.write_bytes((text.split('\n```json\n')[0]+'\n```json\n'+json.dumps(changed)+'\n```\n').encode())
    eq('verifier rejects altered '+field,run('verify_release_revision01.py',verify,'tamper_'+field)!=0,True)
    freeze.write_bytes(body)
wrong=list(verify);wrong[wrong.index('--approval-sha')+1]='0'*64
eq('verifier rejects independently pinned approval mismatch',run('verify_release_revision01.py',wrong,'wrong_approval')!=0,True)
eq('restored disposable release verifies again',run('verify_release_revision01.py',verify,'restored'),0)
put(root/'COMMANDS.json',commands)
put(root/'results.json',dict(passed=True,checks=checks,exceptions=[],formal_release_created=False,
                            before=before.isoformat(),after=after.isoformat(),actual_freeze_time=actual))
print(len(checks),'disposable metadata release assertions passed')
