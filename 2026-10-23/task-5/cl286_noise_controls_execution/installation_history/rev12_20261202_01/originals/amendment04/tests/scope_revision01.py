"""Four-file, exact-byte function inventory against the retained pre-revision sources."""
import hashlib
import json
from pathlib import Path
from function_scope04 import functions
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OLD=TASK/'amendment04_revision01_baseline/amendment04';OUT=TASK/'amendment04_revision02_checks'
ALLOWED={
 'cl286_controller.py':{'append_receipt':'3 pending append transaction','receipt_text':'2/4 uncertainty and DATA wording','inspect_journal':'3 recover tail before parsing','main':'1 reconcile before eligibility'},
 'cl286_truth.py':{'persist_role_result':'4 DATA ownership/capacity','recover_role_result':'4 authenticated DATA reference',
 'process_identity':'5/6 read-only process metadata','same_process':'6 permission-aware identity','group_present':'6 boot/session/birth and inherited launch owner',
 'reject_incomplete_open':'1/2 refuse incomplete or uncertain opens','RunSession.__init__':'7 startup identity','RunSession.__enter__':'7 committed launch recovery/eligibility',
 'RunSession.__exit__':'ack timeout terminal classification','FileJournal.exchange':'Revision02 item 16 dedicated acknowledgement deadline type','transport_operation':'1/7 reconciliation and startup transactions',
 'run_role':'4 continuation payload destination and A wording only','interrupted_receipt':'2 explicitly added permission: unknown constructor gap',
 'run_truth_stage':'1/4/7/9 continuation/preparation/cross transaction','run_truth_stage.run':'1/4 receipt reconciliation and DATA recovery','main':'1 reconcile RPC route'},
 'cl286_preflight.py':{'training_process_present':'5 original PID command/birth identity','training_epoch_check':'5 unproven crashed training stops; active 1800 invariant',
 'run_preflight':'7/8 preparation/e attempt directories; ack timeout continuation','run_preflight.step':'ack timeout eligible i retry'},
 'cl286_runtime.py':{}}
NEW={
 'cl286_controller.py':{'durable_local_record':'3 prewrite publication','recover_pending_append':'3 exact suffix recovery',
                       'pending_directory':'Revision02 item 12 task-owned transaction directory','preflight_log_guard':'Revision02 item 13 read-only preflight finally'},
 'cl286_truth.py':{'startup_lock':'7 startup serialization','reconcile_launch':'7 history commit recovery','starter_present':'7 spawned ownership before commit',
 'no_role_attempt':'7 truth-free preparation proof','continuation_eligible':'1/2/ack timeout separate eligibility',
 'reconcile_accesses':'1 metadata-only orphan receipts','cross_output_verified':'9 wrapper evidence adoption','cross_transaction':'9 owned archival/retry/checkpoint',
 'process_paths':'Revision02 item 14 explicit enumeration failure','process_metadata':'Revision02 item 14 filtered restricted reads'},
 'cl286_preflight.py':{'run_preflight.perform_probe':'8 fresh synthetic e directory'},'cl286_runtime.py':{}}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[];proof={}
def eq(name,a,b):
    checks.append(dict(case='revision01 four file scope',name=name,actual=a,expected=b,ok=a==b));assert a==b,name
for file,allowed in ALLOWED.items():
    old,new=functions(OLD/file),functions(PKG/file)
    changed={n for n in old if n in new and old[n]['sha256']!=new[n]['sha256']}
    deleted=set(old)-set(new);added=set(new)-set(old)
    eq(file+' no deleted functions',sorted(deleted),[])
    eq(file+' changed functions permitted',changed<=set(allowed),True)
    eq(file+' new functions enumerated',sorted(added),sorted(NEW[file]))
    rows=[]
    for n in sorted(set(old)|set(new)):
        status='new' if n in added else 'changed' if n in changed else 'unchanged'
        if status=='unchanged':eq(file+' exact unchanged '+n,new[n]['sha256'],old[n]['sha256'])
        if n=='FileJournal.exchange':
            normalized=new[n]['body'].replace(b'raise AcknowledgementTimeout(',b'raise TimeoutError(')
            eq(file+' exact unchanged '+n,hashlib.sha256(normalized).hexdigest(),old[n]['sha256'])
        rows.append(dict(function=n,status=status,old_sha256=old.get(n,{}).get('sha256'),new_sha256=new.get(n,{}).get('sha256'),
                         line=new.get(n,{}).get('first'),basis=NEW[file].get(n,allowed.get(n,'every function byte unchanged'))))
    proof[file]=dict(old_file_sha256=digest(OLD/file),new_file_sha256=digest(PKG/file),changed=sorted(changed),deleted=sorted(deleted),new=sorted(added),functions=rows)
for rel in ('cl286_analysis.py','cl286_roles.py','cl286_constructed.py','config.json','cl286_runtime.py'):
    eq('protected entire file '+rel,digest(PKG/rel),digest(OLD/rel))
for folder in ('vendor','authority'):
    for p in (OLD/folder).rglob('*'):
        if p.is_file():eq('protected entire member '+p.relative_to(OLD).as_posix(),digest(PKG/p.relative_to(OLD)),digest(p))
cfg=json.loads((PKG/'config.json').read_text(encoding='utf-8'));am02=json.loads((TASK/'amendment02/config.json').read_text(encoding='utf-8'))
eq('revision03 sliced assertion companion total is five',len(cfg['access_authorities'])-len(am02['access_authorities']),5)
old_role=functions(OLD/'cl286_truth.py')['run_role']['body'];new_role=functions(PKG/'cl286_truth.py')['run_role']['body']
expected=old_role.replace(b"            receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result)",b"            if 'cfg' in locals():\n                receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result, cfg, auth_args)").replace(b'A: no files; aggregates only in final report',b'A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only')
eq('run_role exact two transport substitutions',hashlib.sha256(new_role).hexdigest(),hashlib.sha256(expected).hexdigest())
(OUT/'INHERITED_SCOPE_REVISION01.json').write_bytes((json.dumps(dict(passed=True,checks=checks,exceptions=[],files=proof),ensure_ascii=False,indent=2)+'\n').encode())
print(len(checks),'four-file scope assertions passed')
