"""One permitted P2 harness retry after raw NUL diagnosis; no expectation change.

Allow only the exact os.devnull device before Path.resolve in the test audit
hook. Ordinary files retain the same HDF5 and formal-log protections. Use new
local/remote fixture roots and output names. Apply the same known hook correction
to the not-yet-run P3 draft; update P7's synthetic source to the new P2 fixture.
"""
from pathlib import Path
import ast,base64,difflib,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();changes=[]
diag=json.loads((R/'P2_DEVNULL_DIAGNOSTIC.json').read_bytes());remote=json.loads((R/'p2_diag_remote.stdout.txt').read_bytes())
assert diag['devnull']=='nul' and diag['resolve_exception']['winerror']==87 and 'os_open_devnull_fd' in diag
assert all(not r['exists'] for r in remote if not r['path'].endswith('/BUILT.json'))
def put(oldname,newname,new,reason):
    old=(C/oldname).read_text(encoding='utf-8');compile(new,str(C/newname),'exec')
    with (C/newname).open('x',encoding='utf-8',newline='\n') as f:f.write(new)
    diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=oldname,tofile=newname))
    with (R/(newname+'.diff')).open('x',encoding='utf-8') as f:f.write(diff)
    changes.append(dict(old=oldname,old_sha256=sha(C/oldname),new=newname,new_sha256=sha(C/newname),reason=reason))
anchor="        p=Path(os.fsdecode(args[0]))\n"
injection="        if os.path.normcase(os.fsdecode(args[0]))==os.path.normcase(os.devnull):return\n"+anchor
s=(C/'p2_native_driver.py').read_text(encoding='utf-8');assert s.count(anchor)==1
s=s.replace(anchor,injection).replace('p2_','p2_r1_').replace('p2_r1_remote_entry.py','p2_remote_entry.py').replace('p2c540_01','p2c540_02').replace('P2_RESULT.json','P2_R1_RESULT.json')
put('p2_native_driver.py','p2_r1_native_driver.py',s,'Skip exact NUL device in own audit; new fixture and records; assertions unchanged.')
s=(C/'p2_upload_and_build.py').read_text(encoding='utf-8');assert s.count('/cl540_p2_01')==1
put('p2_upload_and_build.py','p2_r1_upload_and_build.py',s.replace('/cl540_p2_01','/cl540_p2_02'),'New remote root only; original failed tree retained.')
s=(C/'run_p2.py').read_text(encoding='utf-8').replace('p2_','p2_r1_').replace('p2c540_01','p2c540_02')
put('run_p2.py','run_p2_r1.py',s,'New saved driver/upload names and output records; exactly one retry.')
s=(C/'collect_small_fixture_remote.py').read_text(encoding='utf-8');old="('cl540_p2_01','cl540_p3_01')";assert s.count(old)==1
put('collect_small_fixture_remote.py','collect_small_fixture_remote_r1.py',s.replace(old,"('cl540_p2_01','cl540_p2_02','cl540_p3_01')"),'Permit only newly named own P2 retry root for read-only collection.')
s=(C/'collect_small_fixture.py').read_text(encoding='utf-8').replace("choices=['p2','p3']","choices=['p2','p2_r1','p3']").replace("C/'collect_small_fixture_remote.py'","C/'collect_small_fixture_remote_r1.py'")
put('collect_small_fixture.py','collect_small_fixture_r1.py',s,'Read matching new build identity; all count/identity expectations unchanged.')
s=(C/'p3_native_driver.py').read_text(encoding='utf-8');assert s.count(anchor)==1
put('p3_native_driver.py','p3_native_driver_r1.py',s.replace(anchor,injection),'Same diagnosed native audit correction before first P3 execution.')
s=(C/'run_p3.py').read_text(encoding='utf-8');assert s.count('p3_native_driver.py')==1
put('run_p3.py','run_p3_r1.py',s.replace('p3_native_driver.py','p3_native_driver_r1.py'),'Use corrected, not-yet-executed P3 audit hook.')
s=(C/'p7_remote_case.py').read_text(encoding='utf-8');assert s.count('cl540_p2_01')==1
put('p7_remote_case.py','p7_remote_case_r1.py',s.replace('cl540_p2_01','cl540_p2_02'),'Use completed P2 retry scalars; P7 has not run; all population/oracle assertions unchanged.')
s=(C/'p7_upload_and_run.py').read_text(encoding='utf-8');lines=s.splitlines(True);i=next(i for i,l in enumerate(lines) if l.startswith('MEMBERS='));members=ast.literal_eval(lines[i].split('=',1)[1]);body=(C/'p7_remote_case_r1.py').read_bytes();members['p7_remote_case.py']=dict(sha256=hashlib.sha256(body).hexdigest(),body=base64.b64encode(body).decode());lines[i]='MEMBERS='+repr(members)+'\n'
put('p7_upload_and_run.py','p7_upload_and_run_r1.py',''.join(lines),'New source pointer only in embedded P7 harness; extracted production tail identical.')
s=(C/'run_p7.py').read_text(encoding='utf-8');assert s.count("C/'p7_upload_and_run.py'")==1
put('run_p7.py','run_p7_r1.py',s.replace("C/'p7_upload_and_run.py'","C/'p7_upload_and_run_r1.py'"),'Use saved P7 upload; no previous P7 run.')
with (R/'P2_DEVNULL_RETRY_PLAN.json').open('x',encoding='utf-8') as f:json.dump(dict(reason=__doc__,authority='NOTE02r2 B and CL536 supplement; own-tool-only defect; one new-name retry',diagnostic_sha256=sha(R/'P2_DEVNULL_DIAGNOSTIC.json'),remote_raw_diagnostic_sha256=sha(R/'p2_diag_remote.stdout.txt'),changes=changes,scientific_or_behavioral_expectations_changed=False,retry_number=1),f,ensure_ascii=False,indent=2)
print(json.dumps(dict(saved=len(changes),P2_retry_number=1,expectations_changed=False)))
