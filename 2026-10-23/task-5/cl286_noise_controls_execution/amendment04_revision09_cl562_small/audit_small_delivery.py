"""Read retained completed artifacts once; print observations/expectations, no imports of production."""
from pathlib import Path
import datetime,hashlib,json,re,traceback
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';Q=R/'remote_cases'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def report(p):return json.loads(Path(p).read_text(encoding='utf-8').split('\n```json\n')[1].rsplit('\n```',1)[0])
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=True,indent=2);f.write('\n')
checks=[]
def check(name,observed,expected):
    item=dict(name=name,observed=observed,expected=expected,equal=observed==expected);checks.append(item);print(json.dumps(item,ensure_ascii=True),flush=True)
    if not item['equal']:raise AssertionError(name)
before=sha(__file__);save(R/'delivery_audit.before.json',dict(at=datetime.datetime.now().isoformat(),script_sha256=before));error=None;cases={}
try:
    authority_files=[(B.parent/'cl562_cl286_full_read_small_bundle/RULING_CL286_FULL_READ_SMALL_BUNDLE_FIRST.md','5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f'),(B.parent/'cl563_cl286_two_items_read_and_ruling_r1/RULING_CL286_FULL_READ_SMALL_BUNDLE_FIRST_r1.md','747231c2a901bf67207ceb91958e252684c192043a6f3cfb129cac4e1e5d0eed')]
    for p,expected in authority_files:check('authority '+str(p),sha(p),expected)
    oldtext=authority_files[0][0].read_text(encoding='utf-8');newtext=authority_files[1][0].read_text(encoding='utf-8')
    for n in (2,3):
        section=lambda text:text.split('## '+str(n)+' ',1)[1].split('\n## ',1)[0]
        check('CL562/CL563 section '+str(n)+' unchanged',section(newtext),section(oldtext))
    package=load(R/'SMALL_PACKAGE_RESULT.json');check('packaging pass',package['passed'],True)
    check('compile pass',load(R/'SMALL_STATIC_COMPILE.json')['passed'],True)
    for row in load(R/'SMALL_CANDIDATE_IDENTITY.json')['rows']:
        p=B/'amendment04_revision09_candidate_r1/amendment04'/row['relative_path'];check('candidate '+row['relative_path'],sha(p),row['expected'])
    formal=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';check('formal log unchanged',sha(formal),'017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416')
    check('CL560 failed packager preserved',sha(B/'amendment04_revision09_cl560/package_p14_draft.py'),'e11fae1e09931557fb510121c53413da1962efa46e74207062e0e29891260933')
    check('CL560 empty payload preserved',[str(p) for p in (B/'amendment04_revision09_cl560/p14_payload').iterdir()],[])
    check('CL560 report preserved',sha(B/'REPORT_CL286_CL560_P7_SOURCE_COMPARISON_AND_P14_DRAFT_STOP.md'),'870a782029b0cb1ca6bdae4b3caa45cef2a88d07b1908e2aa701ccb82aff8aad')
    check('CL560 design preserved',sha(B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL560.md'),'fe4c2629b1a07dddd678565a8c2e9f95803d7c2a7f14660924859464589e9ae4')
    approval=load(C/'APPROVAL_SMALL_CL562.json');check('small authorization',approval['small_fixture_during_cl308_authorized'],True);check('no CL308 ended claim','cl308_window_released' in approval,False)
    check('training config unchanged',approval['training_watch'],load(C/'p14_small_payload_cl562/production_config.json')['training_watch'])
    for name,key in [('p14_small_native_cl562.py','driver_sha256'),('p14_upload_small_cl562.py','uploader_sha256'),('p14_lock_small_cl562.py','lock_holder_sha256')]:check('approved script '+name,sha(C/name),approval[key])
    manifest=load(C/'p14_small_payload_cl562/PAYLOAD_MANIFEST.json')
    for name,expected in manifest.items():check('payload '+name,sha(C/'p14_small_payload_cl562'/name),expected)
    normal=report(B/'p2c558_01/task/REPORT_CL286.md');order=['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]
    keys=('role','seed','epsilon','opens','gets','closes','unique_windows','planned_windows','status')
    faults={'F1':['not_written']*3,'F2':['not_written','written','written']}
    for name in ('F1','F2'):
        local=B/('p14'+name.lower()+'c562_01');remote=Q/name;native=load(local/'records/NATIVE_RESULT.json');comparison=load(remote/'P14_COMPARISON.json');actual=report(remote/'truth_run_01/REPORT_CL286.md')
        check(name+' native pass',native['passed'],True);check(name+' comparator pass',comparison['passed'],True)
        check(name+' driver exit',load(C/'small_run_records'/(name+'.after.json'))['rc'],0)
        check(name+' comparator identical to native result',comparison,native['result'])
        receipts=[load(remote/'truth_run_01'/(role+'.actual.json')) for role in order]
        check(name+' role order',[r['role'] for r in receipts],order)
        check(name+' opens',[r['opens'] for r in receipts],[1]*15);check(name+' closes',[r['closes'] for r in receipts],[1]*15)
        check(name+' gets',[r['gets'] for r in receipts],[6]*3+[7]*12);check(name+' unique windows',[r['unique_windows'] for r in receipts],[6]*3+[7]*12)
        check(name+' statuses',[r['status'] for r in receipts],['completed']*15)
        check(name+' spawns',[json.loads(line)['role'] for line in (remote/'ROLE_SPAWNS.jsonl').read_text(encoding='utf-8').splitlines()],order)
        check(name+' cross count',comparison['crosses'],6);check(name+' real HDF5 opens',comparison['real_HDF5_opens'],0)
        check(name+' raw statuses',[r['raw_gains']['status'] for r in receipts[:3]],faults[name])
        resources=[load(remote/'truth_run_01'/(role+'.raw_resources.json')) for role in order[:3]]
        check(name+' resources match saved comparator',[r['resources'] for r in comparison['raw_checks']],resources)
        if name=='F1':
            event=resources[0]['stream_writes'][0];check('F1 partial write before ENOSPC',0<event['actual_bytes']<event['requested_bytes'],True)
            check('F1 no residual flags',[r['no_residual'] for r in comparison['raw_checks']],[True]*3)
        else:
            check('F2 capacity actual bytes',resources[0]['actual_stream_bytes'],0)
            check('F2 positive slices',[r['positive_slices'] for r in comparison['raw_checks'][1:]],[48,48])
            check('F2 written byte counts',[r['actual_stream_bytes'] for r in resources[1:]],[r['raw_gains']['bytes'] for r in receipts[1:3]])
            pure=load(local/'records/RECEIPT_MISSING_RAW_PURE.json');check('missing-field pure calls',pure['pure_function_calls'],1);check('missing-field SSH calls',pure['ssh_calls'],0);check('missing-field expected text included',pure['expected'] in pure['observed'],True)
        science=lambda data:{k:v for k,v in data.items() if k not in ('source_identities','accesses')}
        check(name+' science matches saved normal report',science(actual),science(normal))
        check(name+' every access count matches normal',[{k:r.get(k) for k in keys} for r in actual['accesses']],[{k:r.get(k) for k in keys} for r in normal['accesses']])
        product_lines=load(local/'records/RECEIPT_TEXT_LINES.json');log=local/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';lines=log.read_text(encoding='utf-8').splitlines()
        for row in product_lines:check(name+' '+row['role']+' exact product line',lines[row['observed']['line_number']-1],row['observed']['text']);check(name+' '+row['role']+' expected product text',row['expected'] in row['observed']['text'],True)
        stderr=[]
        paths=list(local.rglob('*.stderr.txt'))+[C/'small_run_records'/(name+'.stderr.txt')]
        for p in paths:
            text=p.read_text(encoding='utf-8',errors='replace');stderr.append(dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size,denied_lines=[dict(line=i+1,text=line) for i,line in enumerate(text.splitlines()) if 'P14_DENIED' in line]))
        merged=remote/'truth_run_01/run.log';merged_denied=[dict(line=i+1,text=line) for i,line in enumerate(merged.read_text(encoding='utf-8',errors='replace').splitlines()) if 'P14_DENIED' in line]
        check(name+' stderr P14_DENIED count',sum(len(r['denied_lines']) for r in stderr),0);check(name+' merged remote run.log P14_DENIED count',len(merged_denied),0)
        check(name+' native formal hash before',load(local/'records/native.before.json')['formal_sha256'],sha(formal));check(name+' native formal hash after',load(local/'records/native.after.json')['formal_sha256'],sha(formal))
        cases[name]=dict(native=native,comparison=comparison,resources=resources,product_lines=product_lines,stderr=stderr,merged_log=dict(path=str(merged),sha256=sha(merged),denied_lines=merged_denied),seconds=load(C/'small_run_records'/(name+'.after.json'))['at']-load(C/'small_run_records'/(name+'.before.json'))['at'])
    readlines=(R/'readonly_r1_query.stdout.txt').read_text(encoding='utf-8').splitlines();query=json.loads(next(line[len('CL562_READONLY '):] for line in readlines if line.startswith('CL562_READONLY ')))
    save(R/'READONLY_RESULT.json',query)
    changes=[]
    for row in load(R/'SOURCE_CHANGES.json'):
        a,b=Path(row['old']),Path(row['new']);check('retained old source '+a.name,sha(a),row['old_sha256']);check('new source '+b.name,sha(b),row['new_sha256']);changes.append(dict(**row,byte_identical=a.read_bytes()==b.read_bytes(),text_identical=a.read_text(encoding='utf-8')==b.read_text(encoding='utf-8')))
    save(R/'SMALL_DELIVERY_AUDIT.json',dict(passed=True,at=datetime.datetime.now().isoformat(),checks=checks,cases=cases,read_only=query,changes=changes,approval=approval,missing_raw_pure=load(B/'p14f2c562_01/records/RECEIPT_MISSING_RAW_PURE.json'),N_started=False,subagents_used=False))
    print('DELIVERY_AUDIT '+json.dumps(dict(passed=True,checks=len(checks),cases=list(cases),N_started=False)),flush=True)
except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc());raise
finally:
    save(R/'delivery_audit.after.json',dict(script_sha256=sha(__file__),unchanged=sha(__file__)==before,error=error,checks_so_far=checks));assert sha(__file__)==before
