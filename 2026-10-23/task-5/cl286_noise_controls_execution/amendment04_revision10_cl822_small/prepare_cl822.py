"""Prepare an isolated CL822 derivative of the CL562 rehearsal without network use."""
from pathlib import Path
import base64, datetime, hashlib, json, shutil, sys

D=Path(__file__).resolve().parent
B=D.parent
O=B/'amendment04_revision09_cl562_small'
P=D/'p14_small_payload_cl562'
AUTH='48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b'
OLD='5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):
    with p.open('x',encoding='utf8',newline='\n') as f:f.write(s)
def save(p,obj):write(p,json.dumps(obj,ensure_ascii=True,sort_keys=True,indent=2)+'\n')
def text(p):return p.read_text(encoding='utf-8')
def replace(s,old,new):
    assert old in s,old
    return s.replace(old,new)
def main():
    assert sha(B.parent/'cl822_cl286_revision10_child_exit/DISPATCH_CL286_REVISION_10_CHILD_EXIT.md')==AUTH
    shutil.copytree(O/'p14_small_payload_cl562',P)
    candidate=B/'amendment04_revision10_candidate/amendment04'
    for path in (P/'candidate').rglob('*'):
        if path.is_file():
            source=candidate/path.relative_to(P/'candidate')
            if path.name=='cl286_truth.py':shutil.copyfile(source,path)
            else:assert sha(path)==sha(source),path
    plan=json.loads(text(P/'PLAN.json'))
    plan.update(remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01',
                local_roots={c:str(D/('local_'+c)) for c in ('F1','F2')},authority_sha256=AUTH)
    (P/'PLAN.json').write_text(json.dumps(plan,indent=2),encoding='utf8')
    common=P/'p14_common.py'
    common.write_text(replace(text(common),OLD,AUTH),encoding='utf8')
    runtime=P/'p14_runtime.py'
    s=text(runtime)
    anchor='        return original(self,*a,**k)'
    replacement="""            if self._args[3]=='A1':
                from cl822_fault import completed_then_exit
                self._target=completed_then_exit
        return original(self,*a,**k)"""
    runtime.write_text(replace(s,anchor,replacement),encoding='utf8')
    shutil.copy(D/'cl822_fault.py',P)
    shutil.copy(D/'check_case.py',P)
    shutil.copy(D/'cl822_scope.py',P)
    for name in ('p14_prepare_remote.py','p14_runtime.py'):
        path=P/name
        marker='ROOT=Path(__file__).resolve().parent'
        path.write_text(replace(text(path),marker,marker+'\nfrom cl822_scope import install_scope\ninstall_scope(ROOT)'),encoding='utf8')
    
    driver=replace(text(O/'p14_small_native_cl562.py'),OLD,AUTH)
    driver=replace(driver,"formal=Path(plan['formal_log']);assert sha(formal)==approval['formal_log_sha256'];", "formal=Path(plan['formal_log']);")
    driver=replace(driver,"first=CT.main(args)","first=CT.main(args)\n        if name=='F2':\n            check_failed_case(CT, args, task, rec, first, log, initial_number, plan, approval_path, info)\n            return")
    driver=replace(driver,"assert before==a['formal_log_sha256']==sha(log) and CT.last_number(log.read_bytes())==a['formal_last_number']==46","initial_number=CT.last_number(log.read_bytes())\n        save(rec/'initial_copy.json',dict(number=initial_number,sha256=sha(log)))")
    driver=replace(driver,'==61 and','==initial_number+15 and')
    driver=replace(driver,'list(range(47,62))','list(range(initial_number+1,initial_number+16))')
    driver=replace(driver,"assert result['passed'];save", """assert result['passed']
        extra=collect_case(plan,approval_path,info,rec)
        assert extra['status']=='completed' and extra['compared']==15
        receipt=final['receipts'][0]['receipt']['payload']
        assert receipt['status']=='completed' and receipt['child_exitcode']==1
        assert CT.receipt_text(receipt) in log.read_text(encoding='utf-8')
        save""")
    driver=replace(driver,";assert sha(formal)==before","")
    driver=replace(driver,"sys.addaudithook(guard);sys.path.insert", "sys.addaudithook(guard);from cl822_scope import install_scope;install_scope(rec);sys.path.insert")
    driver=replace(driver,"def main():",text(D/'case_driver_addition.py')+'\ndef main():')
    write(D/'p14_small_native_cl562.py',driver)
    shutil.copy(O/'p14_lock_small_cl562.py',D)
    manifest={p.relative_to(P).as_posix():sha(p) for p in P.rglob('*') if p.is_file() and p!=P/'PAYLOAD_MANIFEST.json'}
    (P/'PAYLOAD_MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
    members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in P.rglob('*') if p.is_file()}
    upload=replace(text(O/'p14_upload_small_cl562.py'),OLD,AUTH).splitlines()
    upload=[('MEMBERS='+repr(members)) if l.startswith('MEMBERS=') else 'ROOT=Path('+repr(plan['remote_root'])+')' if l.startswith('ROOT=Path(') else l for l in upload]
    write(D/'p14_upload_small_cl562.py','\n'.join(upload)+'\n')
    (D/'records').mkdir()
    for p in list(P.rglob('*.py'))+[D/'p14_small_native_cl562.py',D/'p14_upload_small_cl562.py']:compile(p.read_bytes(),str(p),'exec')
    a=json.loads(text(O/'APPROVAL_SMALL_CL562.json'))
    now=datetime.datetime.now(datetime.timezone.utc)
    for k in list(a):
        if k.startswith('formal_log_') or k=='formal_last_number':del a[k]
    a.update(ruling_path=str(B.parent/'cl822_cl286_revision10_child_exit/DISPATCH_CL286_REVISION_10_CHILD_EXIT.md'),ruling_sha256=AUTH,reason='CL822 synthetic rehearsal and S1/S2',not_before_utc=now.isoformat(),expires_at_utc=(now+datetime.timedelta(hours=8)).isoformat(),payload_manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'),driver_sha256=sha(D/'p14_small_native_cl562.py'),uploader_sha256=sha(D/'p14_upload_small_cl562.py'),lock_holder_sha256=sha(D/'p14_lock_small_cl562.py'))
    save(D/'APPROVAL.json',a)
    save(D/'records/LOCAL_PREPARED.json',dict(time=now.isoformat(),remote_root=plan['remote_root'],scripts={p.name:sha(p) for p in D.glob('*.py')},manifest=sha(P/'PAYLOAD_MANIFEST.json'),approval=sha(D/'APPROVAL.json'),sources=[str(O),str(candidate)]))
if __name__=='__main__':main()
