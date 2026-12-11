"""Local freeze/evidence operations; no subprocess, network, SDK or Linux calls."""
import argparse
import ast
import difflib
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).parent
OLD=ROOT.parent/'task_D_order_compare_kernel_candidate_v0_2'

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def put(name,value):
    path=ROOT/name
    raw=value.encode('utf-8') if isinstance(value,str) else (json.dumps(value,ensure_ascii=True,indent=2)+'\n').encode('ascii')
    with path.open('xb') as stream:stream.write(raw)

def freeze():
    old_manifest=json.loads((OLD/'FILES.json').read_bytes())
    old_records=[]
    for name,expected in old_manifest['files'].items():
        actual=sha(OLD/name)
        if actual!=expected:raise ValueError('old candidate changed '+name)
        old_records.append({'path':str(OLD/name),'sha256':actual})
    unchanged=['contract.py','protocol.py','prepare_stdin.py','linux_kernel.py','cases.py','v0_basis.py','remote.py',
        'real_comparison_entry.py','tests_local.py','tests_revision.py','SOURCE_BINDINGS.json','SOURCE_CONTRACT_EXCERPTS.md']
    unchanged += ['comparison/'+p.name for p in sorted((ROOT/'comparison').iterdir()) if p.is_file()]
    for name in unchanged:
        if sha(ROOT/name)!=sha(OLD/name):raise ValueError('out-of-scope change '+name)
    fixture=ROOT/'fixtures/registered_host_matches.stdout'
    if sha(fixture)!='750d0895404c8db8b02c4e0ff94d8c7ebd8b35c5e31170b3e5f4bedb1331310b':raise ValueError('public fixture binding')
    put('ORIGINALS_UNCHANGED.json',{'original_manifest_sha256':sha(OLD/'FILES.json'),
        'old_manifest_entries':old_records,'unchanged_copied_files':{name:sha(ROOT/name) for name in unchanged},
        'public_fixture_sha256':sha(fixture)})
    diff=[]
    for name,oldname in [('validation_entry.py','validation_entry.py'),('launch_once.py','launch_prep_02/prepared_wrapper.py'),
                         ('tests_launch.py',None),('local_boundary_once.py',None)]:
        before=(OLD/oldname).read_text(encoding='utf-8').splitlines(True) if oldname else []
        after=(ROOT/name).read_text(encoding='utf-8').splitlines(True)
        diff.extend(difflib.unified_diff(before,after,fromfile='v0_2/'+str(oldname),tofile='v0_3/'+name))
    put('FINAL.diff',''.join(diff))
    put('PREPARED_COMMAND.json',{'status':'PENDING_NEW_EXPLICIT_APPROVAL_NOT_EXECUTED',
        'argv':[sys.executable,'-B','-S',str(ROOT/'launch_once.py'),'--execute'],
        'actual_entry_argv':[sys.executable,'-B','-S',str(ROOT/'validation_entry.py'),
            '--approval',str(ROOT/'USER_EXECUTION_APPROVAL.json'),'--transport',str(ROOT/'TRANSPORT_ASCII.json'),
            '--output',str(ROOT/'execution_v0_3_attempt1/cases')],
        'source_approval_template':'APPROVAL_PENDING.json','future_approval_file':'USER_EXECUTION_APPROVAL.json',
        'future_output':str(ROOT/'execution_v0_3_attempt1'),'server_execution_approved':False})
    listing={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*')) if p.is_file()}
    put('FILES.json',{'schema':'local-kernel-candidate-files-v1','server_execution_approved':False,'files':listing})
    from contract import CASES
    put('APPROVAL_PENDING.json',{'approved':False,'server_execution_approved':False,'production_authorized':False,
        'real_comparison_authorized':False,'entry':'validation_v1_v8','cases':list(CASES),
        'manifest_sha256':sha(ROOT/'FILES.json'),'scope':'PENDING_SEPARATE_REVIEW_NOT_AN_EXECUTION_APPROVAL'})
    print(json.dumps({'FILES_sha256':sha(ROOT/'FILES.json'),'manifest_entries':len(listing),
        'pending_sha256':sha(ROOT/'APPROVAL_PENDING.json'),'copied_unchanged':len(unchanged)}))

def finish():
    manifest=json.loads((ROOT/'FILES.json').read_bytes())
    for name,expected in manifest['files'].items():
        if sha(ROOT/name)!=expected:raise ValueError('final candidate changed '+name)
    run=json.loads((ROOT/'local_evidence/REGRESSION.json').read_bytes())
    boundary=json.loads((ROOT/'local_evidence/entry_boundary/RAW_RESULT.json').read_bytes())
    if run['regression_exit']!=0 or run['boundary_exit']!=0 or not run['same_frozen_code']:
        raise RuntimeError('local result not complete; preserve failure evidence')
    put('HANDOFF.json',{'status':'LOCAL_CANDIDATE_DELIVERED_NO_SERVER_EXECUTION','FILES_sha256':sha(ROOT/'FILES.json'),
        'pending_sha256':sha(ROOT/'APPROVAL_PENDING.json'),'request_sha256':sha(ROOT/'REQUEST.md'),
        'diff_sha256':sha(ROOT/'FINAL.diff'),'regression':run,
        'actual_boundary_reached_once':boundary['boundary_reached_once'],
        'only_local_keygen_spawned':boundary['only_local_keygen_spawned'],'ssh_spawned':boundary['ssh_spawned'],
        'future_approval_exists':(ROOT/'USER_EXECUTION_APPROVAL.json').exists(),
        'future_output_exists':(ROOT/'execution_v0_3_attempt1').exists(),
        'real_comparison':'BLOCKED_NOT_RUN'})
    put('DELIVERY_FILES.json',{p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)}
        for p in sorted(ROOT.rglob('*')) if p.is_file()})
    print(json.dumps({'handoff_sha256':sha(ROOT/'HANDOFF.json'),'delivery_manifest_sha256':sha(ROOT/'DELIVERY_FILES.json')}))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('mode',choices=['freeze','finish']);args=parser.parse_args()
    freeze() if args.mode=='freeze' else finish()
