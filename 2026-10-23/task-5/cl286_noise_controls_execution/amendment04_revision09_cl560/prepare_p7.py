"""CL560 one retry: approved guard/inventory/timing and new isolated root only."""
from pathlib import Path
import ast,base64,difflib,hashlib,json,traceback
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';OLD=B/'amendment04_revision09_cl558_retry';PRE=B/'amendment04_revision09_cl540_prelaunch'
R.mkdir(exist_ok=True);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before={str(p):sha(p) for p in (Path(__file__),C/'p7_guard_overlay.py',C/'p7_before_query.py')};save('prepare.before.json',dict(scripts=before));rc=1
try:
    assert sha(PRE/'p7_production_tail.py')=='c9fd9276ab9d7bd729981a4950abcfbf80fb157e42431ca35d99ec0028bc2cee'
    assert sha(PRE/'p7_remote_case.py')=='217e62ab155a7930b3c577419e7d4e50a1e62980d5404835326a02fff3a53d16'
    old=(OLD/'p7_remote_case_r1.py').read_text(encoding='utf-8');s=old
    begin=s.index('def guard(');end=s.index('sys.addaudithook(guard)')
    s=s[:begin]+'from p7_guard_overlay import guard, inventory_before_tail, timed_tail\n'+s[end:]
    oldcall='report_start=time.monotonic();report=T.p7_tail(roles,binding,provenance,search,shares,extras,db,V_ok,receipts,run_dir);elapsed=time.monotonic()-report_start'
    newcall='inventory_before_tail(binding)\n    report_start=time.monotonic();report=timed_tail(T.p7_tail,tail,roles,binding,provenance,search,shares,extras,db,V_ok,receipts,run_dir);elapsed=time.monotonic()-report_start'
    assert s.count(oldcall)==1;s=s.replace(oldcall,newcall)
    assert old[old.index('    checks=[]'):]==s[s.index('    checks=[]'):]
    compile(s,'p7_remote_case_cl560.py','exec')
    with (C/'p7_remote_case_cl560.py').open('x',encoding='utf-8',newline='\n') as f:f.write(s)
    with (R/'p7_remote_case.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile=str(OLD/'p7_remote_case_r1.py'),tofile=str(C/'p7_remote_case_cl560.py'))))
    upload=(OLD/'p7_upload_and_run_r1.py').read_text(encoding='utf-8');lines=upload.splitlines(True);ix=next(i for i,l in enumerate(lines) if l.startswith('MEMBERS='));members=ast.literal_eval(lines[ix].split('=',1)[1])
    assert members['p7_production_tail.py']['sha256']==sha(PRE/'p7_production_tail.py')
    for name,src in [('p7_remote_case.py',C/'p7_remote_case_cl560.py'),('p7_guard_overlay.py',C/'p7_guard_overlay.py')]:
        data=src.read_bytes();members[name]=dict(sha256=hashlib.sha256(data).hexdigest(),body=base64.b64encode(data).decode())
    lines[ix]='MEMBERS='+repr(members)+'\n';newupload=''.join(lines).replace('/cl540_p7_01','/cl560_p7_01')
    compile(newupload,'p7_upload_cl560.py','exec')
    with (C/'p7_upload_cl560.py').open('x',encoding='utf-8',newline='\n') as f:f.write(newupload)
    with (C/'p7_production_tail.py').open('xb') as f:f.write((PRE/'p7_production_tail.py').read_bytes())
    with (C/'run_saved_local.py').open('xb') as f:f.write((OLD/'run_saved_local.py').read_bytes())
    for p in (C/'p7_guard_overlay.py',C/'p7_before_query.py'):compile(p.read_bytes(),str(p),'exec')
    save('PREPARATION.json',dict(reason=__doc__,original_case_sha256=sha(OLD/'p7_remote_case_r1.py'),new_case_sha256=sha(C/'p7_remote_case_cl560.py'),original_tail_sha256=sha(PRE/'p7_production_tail.py'),new_tail_sha256=sha(C/'p7_production_tail.py'),numeric_assertion_suffix_byte_identical=True,source_fixture='/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01',new_fixture='/home/thsxw/cl131/cl286_noise_controls_execution/cl560_p7_01',members={k:v['sha256'] for k,v in members.items()}));rc=0
except BaseException:
    with (R/'prepare.stderr.txt').open('x',encoding='utf-8') as f:f.write(traceback.format_exc())
    raise
finally:
    after={p:sha(Path(p)) for p in before};save('prepare.after.json',dict(rc=rc,scripts=after,unchanged=before==after));assert before==after
print(json.dumps(dict(rc=rc,assertions_unchanged=True)))
