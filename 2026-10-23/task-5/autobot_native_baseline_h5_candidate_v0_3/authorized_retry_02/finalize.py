"""Freeze this authorized local integration and readback evidence; no execution."""
import ast,datetime,difflib,hashlib,json,time
from pathlib import Path
HERE=Path(__file__).resolve().parent;CAND=HERE.parent;WORK=CAND.parent
OLD=WORK/'autobot_native_baseline_h5_candidate_v0_2'
READ=WORK/'readonly_h5_four_indices_20261027'
def raw(p):return Path(p).read_bytes()
def sha(p):return hashlib.sha256(raw(p)).hexdigest()
def load(p):return json.loads(raw(p).decode('utf-8-sig'))
def data(obj):return (json.dumps(obj,ensure_ascii=True,indent=2,sort_keys=True)+'\n').encode('ascii')
def put(p,obj):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(obj if isinstance(obj,bytes) else data(obj))
def refresh(name,obj):
    p=CAND/name
    if p.exists():put(HERE/'prior_handoff'/name,raw(p))
    p.write_bytes(obj if isinstance(obj,bytes) else data(obj))
def binding(p):return {'path':str(Path(p).resolve()),'sha256':sha(p),'bytes':Path(p).stat().st_size}
def iso(ns):return datetime.datetime.fromtimestamp(ns/1e9,datetime.timezone.utc).isoformat()
def manifest(root):
    return {'files':{str(p.relative_to(root)).replace('\\','/'):sha(p) for p in sorted(root.rglob('*')) if p.is_file() and p!=root/'FILES.json'}}

def main():
    checks=load(HERE/'CHECKS.json');prior=load(CAND/'FILES.json')
    assert sha(CAND/'FILES.json')=='e57658dbad6cafdc0c8417cf940e234b2d76eae819796a39c8e74ad2230e8ad9'
    assert checks['code_before']==checks['code_after']
    assert {p.name:sha(p) for p in CAND.glob('*.py')}==checks['code_after']
    base=load(OLD/'FILES.json')['files'];unchanged=[];changed=[]
    for name,digest in base.items():
        assert sha(OLD/name)==digest
        row={'path':name,'v02_sha256':digest,'v03_sha256':sha(CAND/name)}
        (unchanged if row['v02_sha256']==row['v03_sha256'] else changed).append(row)
    code_changes=[r['path'] for r in changed if r['path'].endswith('.py')]
    assert sorted(code_changes)==['h5_budget.py','h5_cli.py','h5_contract.py']
    put(HERE/'SOURCE_COMPARISON.json',{'unchanged':unchanged,'changed':changed,'new_module':binding(CAND/'future_obligations.py'),
        'runtime_guard_ledger_science_shared_gate_unchanged':True})
    code_diff=''
    for name in code_changes+['future_obligations.py']:
        before=raw(OLD/name).decode('utf-8').splitlines(True) if (OLD/name).exists() else []
        code_diff+=''.join(difflib.unified_diff(before,raw(CAND/name).decode('utf-8').splitlines(True),fromfile='v02/'+name,tofile='v03/'+name))
    put(HERE/'IMPLEMENTATION.diff',code_diff.encode('utf-8'))
    receipt={'status':'AUTHORIZED_RETRY_APPLIED_ONCE','original_denial':binding(CAND/'BUDGET_INTEGRATION_DENIED.json'),
      'prior_handoff_manifest_sha256':sha(CAND/'FILES.json'),'patch_tool':'apply_patch','tool_success_result':{},
      'exact_original_targets':code_changes,'old_files_confirmed_unchanged_before_retry':True,
      'new_relevant_authorization':{'parent_thread':'01a1633e-5afd-70fe-82ac-c43894b9e01e','user_quote':'批准，vpn已开启',
      'scope':'local future-obligation integration plus separate fixed-four-index read; not runtime semantics/H5/production'},
      'retry_count':1,'local_plan_permissions_all_false':not any(load(CAND/'PLAN_CANDIDATE.json')['permissions'].values()),
      'ledger_rpc':0,'h5_build':0,'test_results':binding(HERE/'CHECKS.json')}
    put(HERE/'RETRY_RECEIPT.json',receipt)
    refresh('BASIC_CHECKS.json',checks)
    status={'status':'LOCAL_FUTURE_INTEGRATION_COMPLETE_DRAFT_NOT_EXECUTABLE','budget_integration':'APPLIED_ONCE_AFTER_NEW_AUTHORIZATION',
      'module_reached_by_actual_Budget_check':True,'budget_io_in_checks':'SYNTHETIC_ONLY_NO_DB_OR_RPC',
      'local_basic_checks':len(checks['results']),'full_future_documents_bound':True,'future_documents_complete':False,
      'missing':['train/dev per-obligation byte ceilings','dev task/output identities','scenes and wayformer future task rosters/ceilings or explicit closure evidence',
                 'existing registry/source/dev target gaps','existing runtime accounting and SDK guard incompatibility'],
      'actual_byte_semantics_or_guard_changed':False,'candidate_executable':False,'production_authorized':False,
      'SDK_Linux_ledger_H5_tests':'NOT_RUN','original_denial_preserved':True}
    refresh('LOCAL_STATUS.json',status)
    handoff='''LOCAL_FUTURE_INTEGRATION_COMPLETE_DRAFT_NOT_EXECUTABLE

The original denied three-file patch was retried once after new explicit user
authorization, and applied. Original denial and previous handoff are preserved
under authorized_retry_02/prior_handoff and BUDGET_INTEGRATION_DENIED.json.

The actual H5 CLI now binds the independent future scope/amount documents in its
plan and external approval contract. Budget.check passes full per-stage future
amounts to unchanged shared_budget.evaluate. Exact ACTIVE/HELD/COMMITTED tasks
are accounted by existing ledger terms, not again as future. No ledger semantics
or calls were executed by this preparation. This does not authorize resume.

Drafts retain 564 train and 146 dev recording rosters; ceilings remain null.
Other registered-stage rosters/amounts are unresolved, not assumed empty/zero.
Both complete flags are false. The real candidate still refuses execution.
No USER execution approval was generated; pending remains false.

17 stdlib/synthetic checks passed/rejected as expected, including the real
Budget.check with synthetic inventory and free-space only. No SDK, Linux,
H5, live ledger or runtime test. Runtime guard, native sorting, double processing,
parent/worker lifecycle and shared four-gate formula are byte-identical to v02.

Separate authorized index readback: ../readonly_h5_four_indices_20261027.
One SSH exit0 retrieved all four registered SHA-matched files. Opcode scan found
forbidden numpy globals/REDUCE/BUILD in both summary pickles. Parsing stopped
before constructing any objects; no new scene/anchor association is claimed.
No runtime/helper/link policy change and no production/H5 authorization.
'''
    refresh('HANDOFF.txt',handoff.encode('ascii'))
    full=code_diff
    for name in ('PLAN_CANDIDATE.json','APPROVAL_PENDING.json','FUTURE_SCOPE_DRAFT.json','FUTURE_OBLIGATIONS_DRAFT.json'):
        before=raw(OLD/name).decode('utf-8').splitlines(True) if (OLD/name).exists() else []
        full+=''.join(difflib.unified_diff(before,raw(CAND/name).decode('utf-8').splitlines(True),fromfile='v02/'+name,tofile='v03/'+name))
    refresh('FINAL.diff',full.encode('utf-8'))
    refresh('FILES.json',manifest(CAND))
    # The archived former FILES did not exist when the new manifest was gathered;
    # add that archive binding now, without any self-referential digest.
    final=manifest(CAND);(CAND/'FILES.json').write_bytes(data(final))
    for name,h in final['files'].items():assert sha(CAND/name)==h

    read=load(READ/'READBACK.json');parse=load(READ/'PARSE_RESULT.json');assert read['accepted']
    assert parse['status']=='STOPPED_FORBIDDEN_OPCODE_NO_UNPICKLE' and parse['objects_constructed']==0
    prior_inputs=WORK/'h5_native_baseline_inputs_draft_v0_2/SUMMARY.json'
    coverage=load(prior_inputs)
    put(READ/'ASSOCIATION_STATUS.json',{'status':'STOPPED_AT_OPCODE_ALLOWLIST_NO_NEW_ASSOCIATION',
       'prior_summary':binding(prior_inputs),'coverage_unchanged':coverage,'new_joins':0,'new_conflicts':None,
       'new_conflicts_note':'not evaluated: no index object parsed; not a claim of no conflicts',
       'target_summary_interpreted':False,'normal_unpickle_used':False,'allowed_globals':[],
       'safe_mapping_opcode_scan_only':True,'scenes_opened':0})
    execution={'read_status':'COMPLETE_SHA_MATCHED','read_receipt':binding(READ/'SSH_EXIT.json'),
      'local_start_utc':iso(read['receipt']['local_started_ns']),'local_end_utc':iso(read['receipt']['local_finished_ns']),
      'server_start_utc':iso(read['final']['server_started_ns']),'server_end_utc':iso(read['final']['server_finished_ns']),
      'clocks_not_assumed_synchronized':True,'ssh_exited':read['receipt']['exit_code']==0,'ssh_attempts':1,
      'parse_status':parse['status'],'parser_tool_observed_exit_code':1,'parser_source_expected_rejection_return':2,
      'exit_note':'recorded exec result was exit_code=1; source return is 2. Not rerun to normalize this reporting discrepancy.',
      'index_bytes':read['final']['bytes'],'unpickled_objects':0,'production_authorized':False,
      'blockers':[{'file':r['path'],'first_forbidden':r['forbidden'][0],
                  'forbidden_opcode_counts':{k:v for k,v in r['counts'].items() if k in ('GLOBAL','STACK_GLOBAL','REDUCE','BUILD')}} for r in parse['files'] if r['forbidden']]}
    put(READ/'OUTCOME.json',execution)
    put(READ/'FILES.json',manifest(READ))
    summary={'A':{'manifest':binding(CAND/'FILES.json'),'plan':binding(CAND/'PLAN_CANDIDATE.json'),'diff':binding(CAND/'FINAL.diff'),
        'scope':binding(CAND/'FUTURE_SCOPE_DRAFT.json'),'amounts':binding(CAND/'FUTURE_OBLIGATIONS_DRAFT.json'),'checks':binding(HERE/'CHECKS.json')},
      'B':{'manifest':binding(READ/'FILES.json'),'outcome':execution,'files':[{k:r[k] for k in ('path','bytes','sha256')} for r in read['records']]}}
    # This cross-delivery summary is outside both bound deliverable roots.
    put(WORK/'h5_budget_and_indices_20261027_RESULT.json',summary)
    print(json.dumps(summary,ensure_ascii=True))

if __name__=='__main__':main()
