"""Bind S3 to CL827, preserving the unchanged candidate/role/fixture byte identities."""
from pathlib import Path
import base64
import datetime as dt
import hashlib
import json
import shutil
import sys
import time

D=Path(__file__).resolve().parent
B=D.parent
OLD=B/'s3cl822'
SRC=OLD/'p14_small_payload_cl562'
DST=D/SRC.name
CAND=B/'amendment04_revision11_candidate/amendment04'
AUTH='154cc95c81ebc16f02d82a08b8594efc0328783ef794f50ff1e75a6768b1715c'
OLD_AUTH='48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b'
DISPATCH=B.parent/'cl827_cl286_revision11_exit_evidence/DISPATCH_CL286_REVISION_11_EXIT_EVIDENCE_RESUME_r2.md'
SUP=DISPATCH.parent/'s1/SUPPLEMENT_CL827_S1_FIXTURE_FIX_RESUME.md'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(p):return json.loads(p.read_bytes())
def put(p,v):p.write_text(json.dumps(v,indent=2,sort_keys=True),encoding='utf-8')
def change(text,old,new):
    assert text.count(old)==1,old
    return text.replace(old,new)

def main():
    assert h(DISPATCH)==AUTH and h(SUP)=='6826a18fa2da5ce96b7602f7fb4fc714f328220952c526691f1ed77b3ce15de5'
    for doc in (DISPATCH,SUP):
        claims=doc.with_name('CLAIMS_'+doc.stem+'.txt').read_text(encoding='utf-8-sig')
        assert h(doc) in claims.lower() and claims.strip().endswith('RESULT: PASS')
    assert h(OLD/'p14_small_native_cl562.py')=='7d172642f3780caea4e343856512076d9cdee84462200e823e2c4f6e1309129c'
    assert h(CAND/'cl286_truth.py')=='eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed'
    assert not DST.exists()
    DST.mkdir()
    oldmanifest=get(SRC/'PAYLOAD_MANIFEST.json')
    for rel,digest in oldmanifest.items():
        assert h(SRC/rel)==digest,rel
        dest=DST/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile((CAND/rel[10:]) if rel.startswith('candidate/') else SRC/rel,dest)
    for p in CAND.rglob('*'):
        if p.is_file():
            rel=p.relative_to(CAND)
            assert p.suffix not in ('.h5','.hdf5','.pyc') and '__pycache__' not in rel.parts
            target=DST/'candidate'/rel
            if not target.exists():
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(p,target)
            assert h(target)==h(p),str(rel)
    fixture='F1'
    plan=get(SRC/'PLAN.json')
    plan.update(remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl827_f3_01',
                local_roots={'F1':str(B/'c827F3')},authority_sha256=AUTH,cases=[fixture])
    assert not (B/'c827F3').exists()
    put(DST/'PLAN.json',plan)
    common=DST/'p14_common.py'
    t=common.read_text().replace(OLD_AUTH,AUTH).replace("['F1','F2']","['F1']")
    common.write_text(t,encoding='utf-8')
    for name in ('cl827_hooks.py','cl827_witness.py'):
        shutil.copyfile(D/name,DST/name)
    runtime=DST/'p14_runtime.py'
    t=change(runtime.read_text(),'    return T','    from cl827_hooks import install as observe\n    observe(T)\n    return T')
    runtime.write_text(t,encoding='utf-8')
    for name in ('p14_lock_small_cl562.py','cl822_scope.py'):
        shutil.copyfile(OLD/name,D/name)
    driver=D/'p14_small_native_cl562.py'
    t=(OLD/driver.name).read_text().replace(OLD_AUTH,AUTH).replace("plan['cases']==['F1','F2']","plan['cases']==['F1']")
    t=change(t,'    withholding=False','    withholding=True')
    t=change(t,"r['receipt']['sequence']<5","r['receipt']['role']=='A1'")
    a=t.index('        first=CT.main(args)')
    b=t.index('    except BaseException as e:error',a)
    t=t[:a]+'''        from verify_f3 import witness,finish
        native=sys.modules[__name__]
        first=CT.main(args)
        stopped=load(task/'truth_run_01/remote_final_status.json')
        assert first!=0 and stopped['terminal']['status']=='ack_timeout'
        assert stopped['terminal']['generation']==1 and '002_A2' in stopped['terminal']['error']
        before_continue=witness(native,plan,approval_path,info,rec,'before')
        assert before_continue['first']['generation']==1
        withholding=False
        resumed=CT.main(args+['--continue','truth_run_01'])
        finish(native,CT,root,rec,log,initial_number,plan,approval_path,info,before_continue,resumed)
        assert sha(formal)==before
'''+t[b:]
    driver.write_text(t,encoding='utf-8')
    manifest={p.relative_to(DST).as_posix():h(p) for p in sorted(DST.rglob('*')) if p.is_file() and p.name!='PAYLOAD_MANIFEST.json'}
    put(DST/'PAYLOAD_MANIFEST.json',manifest)
    data={p.relative_to(DST).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(DST.rglob('*')) if p.is_file()}
    lines=(OLD/'p14_upload_small_cl562.py').read_text(encoding='ascii').splitlines()
    def revised(line):
        if line.startswith('ROOT=Path('):return 'ROOT=Path('+repr(plan['remote_root'])+')'
        if line.startswith('MEMBERS='):return 'MEMBERS='+repr(data)
        return line.replace(OLD_AUTH,AUTH).replace("['F1','F2']","['F1']")
    up=D/'p14_upload_small_cl562.py'
    up.write_text('\n'.join(map(revised,lines))+'\n',encoding='ascii')
    now=dt.datetime.now(dt.timezone.utc)
    approval=get(OLD/'APPROVAL.json')
    for k in ['scope_S3','s3_sha256']:approval.pop(k)
    approval.update(cases=[fixture],scope='CL827 F3 only, original F1 fault in gen1',s1_sha256=h(SUP),
                    reason='CL827 r2 and S1',ruling_path=str(DISPATCH),ruling_sha256=AUTH,
                    driver_sha256=h(driver),payload_manifest_sha256=h(DST/'PAYLOAD_MANIFEST.json'),uploader_sha256=h(up),
                    not_before_utc=now.isoformat(),expires_at_utc=(now+dt.timedelta(hours=8)).isoformat())
    put(D/'APPROVAL.json',approval)
    sys.path.insert(0,str(CAND))
    import cl286_controller as ct
    stamp=time.strftime('%Y%m%dT%H%M%S')+'-'+str(time.time_ns())
    task=(B/'c827F3/task').resolve()
    check=[dict(task=str(task),stamp=stamp,resume=r,evidence=str(ct.bounded_evidence(task,'truth_run_01',stamp,False,r))) for r in (False,True)]
    put(D/'BOUNDED_PATHS.json',dict(controller_sha256=h(Path(ct.__file__)),paths=check))
    for p in [*DST.rglob('*.py'),*D.glob('*.py')]:compile(p.read_bytes(),str(p),'exec')
    inventory={p.relative_to(D).as_posix():h(p) for p in sorted(D.iterdir()) if p.is_file()}
    put(D/'BEFORE_RUN.json',dict(at=now.isoformat(),files=inventory,scope='Only F3; synthetic staged source bytes pinned by PAYLOAD_MANIFEST; no release',dispatch=h(DISPATCH),supplement=h(SUP),remote_root=plan['remote_root'],local_root=plan['local_roots']['F1']))
    print(json.dumps(dict(artifact_count=len(manifest),plan=h(D/'ACCEPTANCE.md'),inventory=h(D/'BEFORE_RUN.json'),path_check=check)))
if __name__=='__main__':main()

