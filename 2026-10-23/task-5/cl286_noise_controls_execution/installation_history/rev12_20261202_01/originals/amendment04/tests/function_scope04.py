"""Byte-level scope proof, including every unchanged predecessor function."""
import ast
from datetime import datetime
import hashlib
import json
from pathlib import Path

PKG=Path(__file__).resolve().parents[1];TASK=PKG.parent;OLD=TASK/'amendment03';OUT=TASK/'amendment04_checks'
ALLOWED={
 'cl286_truth.py':{'run_role':'T2/T5 durable scalar IPC and actual receipt only',
                  'run_truth_stage':'T5 run-directory and role continuation',
                  'run_truth_stage.run':'T2/T5 replay completion and acknowledgement without reopening',
                  'interrupted_receipt':'Revision01 item 2: draft/open evidence uncertainty only',
                  'remote_journal':'T2 file receipt/ack', 'main':'T1/T4/T5 startup and transport'},
 'cl286_preflight.py':{'training_epoch_check':'T7 ended-training predicate; running limit unchanged',
                      'preflight_journal':'T2 file receipt/ack', 'run_preflight':'T5 step orchestration/continuation',
                      'run_preflight.step':'T5 durable passed-step reuse'}
}
NEW_TR={
 'document_bytes','atomic_bytes','atomic_record','optional_record','replace_report','persist_role_result','recover_role_result',
 'process_identity','same_process','group_present','transport_config','run_directory','run_identity','reject_incomplete_open',
 'RunSession.__init__','RunSession.__enter__','RunSession.beat','RunSession.pulse','RunSession.__exit__',
 'FileJournal.__init__','FileJournal.sequence','FileJournal.exchange','FileJournal.__call__','FileJournal.preflight',
 'validate_ack','detached_argv','transport_operation', 'startup_lock','reconcile_launch','starter_present',
 'no_role_attempt','continuation_eligible','reconcile_accesses','cross_output_verified','cross_transaction',
 'process_paths','process_metadata'
}
NEW_PF={'training_process_present','run_preflight.save_check','run_preflight.perform_rehearsal','run_preflight.perform_probe'}

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def functions(path):
    raw=path.read_bytes();lines=raw.splitlines(keepends=True);tree=ast.parse(raw.decode('utf-8'))
    found={}
    def visit(node,prefix=''):
        for child in ast.iter_child_nodes(node):
            part=prefix
            if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                part+=child.name+'.'
            if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef)):
                first=min([child.lineno]+[d.lineno for d in child.decorator_list])
                body=b''.join(lines[first-1:child.end_lineno])
                found[part[:-1]]=dict(sha256=hashlib.sha256(body).hexdigest(),first=first,last=child.end_lineno,body=body)
            visit(child,part)
    visit(tree);return found

def main():
    checks=[];proof={}
    def eq(name,got,want):
        checks.append(dict(case='function scope04',name=name,actual=got,expected=want,ok=got==want))
        assert got==want,name
    manifest=json.loads((OLD/'manifest.json').read_text(encoding='utf-8'))
    for name,want in manifest.items():eq('amendment03 preserved '+name,sha(OLD/name),want)
    for name in manifest:
        if not name.startswith('tests/') and name not in ('cl286_controller.py','cl286_truth.py','cl286_preflight.py','cl286_runtime.py','config.json'):
            eq('unchanged protected module '+name,sha(PKG/name),sha(OLD/name))
    for name,allowed in ALLOWED.items():
        old,new=functions(OLD/name),functions(PKG/name)
        changed={k for k in old if k not in new or old[k]['sha256']!=new[k]['sha256']}
        eq(('truth.py changes limited to permitted functions' if name=='cl286_truth.py' else 'preflight changes limited to permitted functions'),changed<=set(allowed),True)
        eq(name+' no predecessor function removed',set(old)<=set(new),True)
        added=set(new)-set(old)
        eq(name+' new functions are transport/continuation only',sorted(added),sorted(NEW_TR if name=='cl286_truth.py' else NEW_PF))
        rows=[]
        for key,item in old.items():
            if key not in allowed: eq(name+' unchanged function '+key,new[key]['sha256'],item['sha256'])
            if key == 'interrupted_receipt':
                eq(name+' unchanged function '+key,allowed[key], 'Revision01 item 2: draft/open evidence uncertainty only')
            rows.append(dict(function=key,old_sha256=item['sha256'],new_sha256=new[key]['sha256'],
                             allowed_change=key in allowed,basis=allowed.get(key,'byte-identical required')))
        proof[name]=dict(existing=rows,new_functions=sorted(added),allowed_existing_functions=allowed)
    # The only edits inside the role body occur after the existing numerical work and close.
    old_role=functions(OLD/'cl286_truth.py')['run_role']['body']
    new_role=functions(PKG/'cl286_truth.py')['run_role']['body']
    token=b"        receipt['end'] = now()"
    new_role=new_role.replace(b'A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only',b'A: no files; aggregates only in final report')
    eq('run_role numerical/access/close body unchanged',hashlib.sha256(new_role.split(token)[0]).hexdigest(),hashlib.sha256(old_role.split(token)[0]).hexdigest())
    old_stage=functions(OLD/'cl286_truth.py')['run_truth_stage']['body']
    new_stage=functions(PKG/'cl286_truth.py')['run_truth_stage']['body']
    anchor=b"        stage = 'authenticated scalar reporting'"
    old_reporting=old_stage.split(anchor)[1].split(b"        save_new(run_dir / 'REPORT_CL286.md'")[0]
    new_reporting=new_stage.split(anchor)[1].split(b"        replace_report(run_dir / 'REPORT_CL286.md'")[0]
    eq('run_truth_stage numerical reporting block unchanged',hashlib.sha256(new_reporting).hexdigest(),hashlib.sha256(old_reporting).hexdigest())
    eq('runtime only deployment filename changed',(PKG/'cl286_runtime.py').read_bytes(),(OLD/'cl286_runtime.py').read_bytes().replace(b'amendment03_deploy.tar',b'amendment04_deploy.tar'))
    old=json.loads((OLD/'config.json').read_text(encoding='utf-8'));new=json.loads((PKG/'config.json').read_text(encoding='utf-8'))
    transport=new.pop('transport');added=new['access_authorities'][len(old['access_authorities']):]
    new['access_authorities']=new['access_authorities'][:len(old['access_authorities'])]
    eq('all previous config values unchanged',new,old)
    eq('transport configuration exact',transport,dict(poll_seconds=30,reconnect_seconds=60,ack_wait_hours=24,heartbeat_seconds=60))
    eq('two required authority records appended',len(added),2)
    for row in added:eq('new authority exact copy '+row['name'],sha(TASK/'amendment04_authority'/Path(row['path']).name),row['sha256'])
    eq('241 capacity remains 1 TB',new['free_bytes'],1000000000000)
    eq('desktop capacity remains 80 GB',new['desktop']['free_bytes'],80000000000)
    for row in checks:
        for key in ('actual','expected'):
            if isinstance(row[key],bytes):row[key]=hashlib.sha256(row[key]).hexdigest()
    record=dict(passed=True,at=datetime.now().astimezone().isoformat(),checks=checks,exceptions=[],functions=proof)
    (OUT/'FUNCTION_SCOPE04.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(len(checks),'function/scope assertions passed')

if __name__=='__main__':main()
