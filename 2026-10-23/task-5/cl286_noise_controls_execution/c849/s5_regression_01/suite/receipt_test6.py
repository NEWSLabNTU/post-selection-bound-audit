"""CL540 test6: retain original sentence checks and add absent raw_gains on stopped A receipts."""
from pathlib import Path
import hashlib,importlib.util,json,sys,time,traceback
C=Path(__file__).resolve().parent;R=C/'records';B=Path('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution')
sys.path[:0]=[str(B/'amendment04_revision12_candidate/amendment04'),str(B/'amendment04_work/pythonlibs')]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
before={str(p):sha(p) for p in (Path(__file__),C/'TEST_PLAN.json')};save('test6.before.json',dict(at=time.time(),scripts=before))
def controller(name,directory):
    spec=importlib.util.spec_from_file_location(name,B/directory/'amendment04/cl286_controller.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
v8=controller('controller_v8','amendment04_revision08_candidate');v9=controller('controller_v9','amendment04_revision09_candidate');new=controller('controller_r1','amendment04_revision12_candidate')
from identities import observe_modules
observe_modules(C, 'receipt_text', (v8,v9,new), None)
old_records=B/'amendment04_revision09_checks/records'
sample=json.loads((old_records/'fault_disk_full.FIRST_RESULT.json').read_bytes())['receipts']
missing=json.loads((old_records/'fault_reduced_fail.FIRST_RESULT.json').read_bytes())['receipts']['A1']
product_prefix='\u4ea7\u7269\uff1a';absent_text='\u672a\u5c1d\u8bd5\uff08\u89d2\u8272\u672a\u5b8c\u6210\u6216\u7ea6\u7b80\u7ed3\u679c\u672a\u843d\u76d8\uff09'
checks=[];error=None
def check(name,got,want):
    row=dict(name=name,got=got,want=want,ok=got==want);checks.append(row)
    assert row['ok'],row
try:
    for role in ('A1','A2','A3'):
        for state,source in [('written',sample['A2']),('not_written',sample['A1']),('absent',missing)]:
            r=dict(source,role=role);text=new.receipt_text(r);previous=v9.receipt_text(r)
            product=next(line for line in text.splitlines() if line.startswith(product_prefix))
            check(role+'/'+state+'/other_lines',[l for l in text.splitlines() if not l.startswith(product_prefix)],[l for l in previous.splitlines() if not l.startswith(product_prefix)])
            if state=='absent':
                check(role+'/absent/exact_phrase',product.endswith(absent_text),True)
                check(role+'/absent/no_not_written', '\u672a\u5199\u6210' in product,False)
            else:
                check(role+'/'+state+'/unchanged_from_rev09',text,previous)
                if state=='written':
                    for key in ('path','bytes','sha256'):check(role+'/written/'+key,str(r['raw_gains'][key]) in product,True)
                else:check(role+'/not_written/reason',r['raw_gains']['reason'] in product,True)
    for prefix in ('B','C'):
        for i in range(1,7):
            r=dict(sample['A1'],role=prefix+str(i),epsilon=.1,epsilon_index=0)
            check(r['role']+'/byte_equal_rev08',new.receipt_text(r).encode().hex(),v8.receipt_text(r).encode().hex())
except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
after={str(p):sha(p) for p in (Path(__file__),C/'TEST_PLAN.json')}
save('test6.result.json',dict(at=time.time(),checks=checks,error=error,scripts_after=after,scripts_unchanged=before==after))
print(json.dumps(dict(checks=len(checks),error=error,scripts_unchanged=before==after)))
assert error is None,error
assert before==after
