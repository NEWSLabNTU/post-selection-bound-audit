"""Save unchanged-scope retests with only the new candidate/root mapping and added missing-field case."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';OLD=C.parent/'amendment04_revision09_checks'
items={
 'scope_check.py':[('amendment04_revision09_candidate','amendment04_revision09_candidate_r1')],
 'local_matrix_case.py':[('amendment04_revision09_candidate/amendment04','amendment04_revision09_candidate_r1/amendment04')],
 'run_local_matrix.py':[('/tmp/cl286_rev09_matrix_20261123_01','/tmp/cl286_rev09_r1_cl540_matrix_20261123_01')]
}
rows=[]
for name,replacements in items.items():
    source=OLD/name;a=source.read_text(encoding='utf-8');b=a
    for old,new in replacements:
        assert b.count(old)==1,(name,old)
        b=b.replace(old,new)
    target=C/name
    with target.open('x',encoding='utf-8',newline='\n') as f:f.write(b)
    rows.append(dict(source=str(source),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),target=str(target),target_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),only_replacements=replacements))
plan=json.loads((OLD/'TEST_PLAN.json').read_bytes())
plan['CL540_retests']=dict(authority='CL540 2.2',scope='Tests 6,8,9 only. Existing assertions remain unchanged; add missing raw_gains receipt case. R1/R2 raw checks present in original matrix remain unchanged.',candidate='amendment04_revision09_candidate_r1')
plan['receipt']+=' CL540: absent raw_gains on an A receipt must state exactly: '+ '\u672a\u5c1d\u8bd5\uff08\u89d2\u8272\u672a\u5b8c\u6210\u6216\u7ea6\u7b80\u7ed3\u679c\u672a\u843d\u76d8\uff09'+'. Other lines unchanged; written/not_written text unchanged relative to rev09.'
with (C/'TEST_PLAN.json').open('x',encoding='utf-8') as f:json.dump(plan,f,ensure_ascii=False,indent=2)
with (R/'retest_preparation.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),scripts=rows,test_plan_sha256=hashlib.sha256((C/'TEST_PLAN.json').read_bytes()).hexdigest(),prepare_script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),f,indent=2)
print(json.dumps(dict(prepared=[r['target'] for r in rows])))
