"""Read saved S3 evidence; no candidate import, tests, links or subprocesses."""
from pathlib import Path
import ast,collections,difflib,hashlib,json,re
T=Path(__file__).resolve().parent.parent
O=Path(__file__).resolve().parent
D=T/'cl286_noise_controls_execution/c849/s3_diag_01'
C=T/'cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda n:json.loads((D/n).read_bytes())
report=D/'REPORT_CL849_S3_DIAGNOSIS.md'
checks=[]
for line in report.read_text(encoding='utf-8').splitlines():
    f=[x.strip() for x in line.split('|')]
    if len(f)==4 and f[1]=='sha':
        p=T/f[2].removeprefix('T5\\').replace('\\','/')
        assert not any(s in str(p.relative_to(T)).lower() for s in ('truth','sealed','confirmation','judgement','封存','真值'))
        observed=sha(p);checks.append(dict(id=f[0],expected=f[3],observed=observed))
assert all(x['expected']==x['observed'] for x in checks)
ops=load('operations.json'); receipt=load('ipc_receipt.json'); before=load('before.json'); after=load('after.json')
errors=[x for x in ops if x['outcome']=='raised']
assert len(errors)==2 and all((x['operation'],x['exception'],x['errno'],x['winerror'])==('os.link','PermissionError',13,5) for x in errors)
assert all('S3 scope denied' not in x['message'] and 'S3 mutation scope denied' not in x['message'] for x in errors)
assert receipt['status']=='stopped' and errors[0]['message'] in receipt['error'] and errors[1]['message'] in receipt['actual_error']
assert len(before)==after['compared']==585 and after['observed_differences']==[]
identity=[]
for m in load('loaded.json')['modules']:
    p=Path(m['path']);assert p.parent==C and p.name in ('cl286_truth.py','cl286_runtime.py')
    identity.append(dict(name=m['name'],saved=m['sha256'],before=before[str(p)],current=sha(p)))
assert all(x['saved']==x['before']==x['current'] for x in identity)
pin=load('PIN_BEFORE.json')
pins=[dict(path=n,expected=h,observed=sha(D/n)) for n,h in pin['files'].items()]
assert all(x['expected']==x['observed'] for x in pins)
old=(C/'tests/test_capacity_revision12.py').read_text(encoding='utf-8')
new=(D/'diagnose.py').read_text(encoding='utf-8')
def functions(s):return {x.name:x for x in ast.parse(s).body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
a,b=functions(old),functions(new)
preserved=[]
for name,node in a.items():
    other=b[name]
    if name=='exercise_child':
        other.body=[n for n in other.body if not (isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='record_receipt')]
    assert ast.dump(node)==ast.dump(other),name
    preserved.append(name)
expected_diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),str(C/'tests/test_capacity_revision12.py'),'diagnose.py'))
assert expected_diff==(D/'diagnostic.diff').read_text(encoding='utf-8')
stdout=(D/'stdout.txt').read_bytes()
assert stdout.index(b'COMPLETE_IPC_RECEIPT ')<stdout.index(b'C_low final status')
coverage=load('scope/coverage.json');calls=load('scope/raw_tool_inputs.json')
counts=collections.Counter(x['agent'] for x in calls)
assert all(counts[k]==v['direct_calls'] for k,v in coverage.items())
relevant=[]
for x in calls:
    s=x['raw_input']
    if x['agent']=='hq' and ('run_once.py' in s or 'preserve.py' in s) and 'apply_patch' not in s:
        relevant.append(x)
old_stop=(D.parent/'REPORT_CL849_S2_STOP.md').read_text(encoding='utf-8')
corrected=(D/'REPORT_CL849_S2_STOP_r3.md').read_text(encoding='utf-8')
strip=lambda s: re.sub(r'\s+',' ',re.sub(r'^Written:.*$','',re.sub(r'\[(?:C|N)\d+\]','',s),flags=re.M)).strip().replace(' .','.')
assert strip(old_stop)==strip(corrected)
result=dict(report_sha256=sha(report),claim_sha_checks=checks,operation_errors=errors,receipt_status=receipt['status'],preservation_record=dict(manifest_entries=len(before),after=after,limit='Recorded before/after equality; not proof against intermediate changes. No current reread of protected-looking synthetic paths.'),loaded_identities=identity,pins=pins,ast_preserved_functions=preserved,case_invocations=sum(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='exercise_child' for n in ast.walk(ast.parse(new))),returncode=load('RETURN.json')['returncode'],scope_counts=dict(counts),scope_total=len(calls),scope_limits='direct inputs only, supplied cutoffs; no global OS audit',relevant_launch_inputs=relevant,stop_report_citation_only_except_timestamp=True)
(O/'AUDIT_S3.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ('operation_errors','claim_sha_checks','relevant_launch_inputs','pins')},ensure_ascii=False,indent=2))
print('RAW_LAUNCH_INPUTS',json.dumps(relevant,ensure_ascii=False))
print('AUDIT_S3_PASS')
