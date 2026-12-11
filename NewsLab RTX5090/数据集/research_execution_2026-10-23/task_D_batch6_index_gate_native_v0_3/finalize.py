"""Publish existing raw local evidence only; no network or test execution."""
import difflib,hashlib,json
from pathlib import Path
H=Path(__file__).resolve().parent;OLD=H.parent/'task_D_batch6_index_gate_native_v0_2'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def put(p,d):
 with p.open('x',encoding='utf-8') as f:json.dump(d,f,indent=2,ensure_ascii=False);f.write('\n')
def binding(p):return {'path':str(p),'sha256':sha(p)}
def main():
 out=H/'delivery';out.mkdir();files=H/'readback_01/files';final=load(files/'reports/FINAL.json')
 before=load(files/'reports/production_before.json');after=load(files/'reports/production_after.json')
 exit_=load(files/'CONTROLLER_EXIT.json');cr=load(files/'reports/C_index_only.receipt.json')
 gate=load(files/'reports/budget_before_index.json');links=load(files/'reports/link_checks.stdout');inventory=load(H/'BUDGET_INVENTORY.json')
 assert before['business_sha256']==after['business_sha256'] and before['counts']==after['counts']
 assert final['test_reservations']==[] and final['test_artifacts']==[] and exit_['exit_code']==cr['exit_code']==1
 registered=load(H/'package/FILES.json');verification=[]
 for rel,want in registered.items():
  assert sha(H/'package'/rel)==want
  if rel.startswith(('C/','E/')):
   assert sha(OLD/'package'/rel)==want
   verification.append({'path':rel,'sha256':want,'previous_v0_2_source_unchanged':True})
 put(out/'SOURCE_UNCHANGED.json',{'C_E_files':verification,'old_package_manifest':binding(OLD/'package/FILES.json'),'new_package_manifest':binding(H/'package/FILES.json')})
 diff=[]
 for name in ('remote_run.py','prepare.py','deploy_once.py','readback_once.py'):
  diff.extend(difflib.unified_diff((OLD/name).read_text().splitlines(True),(H/name).read_text().splitlines(True),fromfile='v0_2/'+name,tofile='v0_3/'+name))
 with (out/'D_WRAPPER_DIFF.patch').open('x',encoding='utf-8') as f:f.write(''.join(diff))
 put(out/'CLASSIFICATION_TABLE.json',{'audit':binding(H/'audit/stdout.json'),'provenance':binding(H/'provenance/stdout.json'),
  'first_missing_reservations_table':inventory['first_missing_schema_path'],
  'entries':inventory['entries'],'observed_accounting':gate['ledgers']})
 source=H.parent/'task_CL_v0_51_recovery_prep/C_index_only_b/evidence_b/readback_final/files/revalidation'
 registry=load(source/'ISOLATION_REGISTRY.json');first=registry['entries'][0];record=load(source/'record-2.json');request=load(source/'request-2.json')
 assert sha(source/'record-2.json')==first['record']['sha256'] and sha(source/'request-2.json')==record['request']['sha256']
 blocker={'stage':'C published_revalidation.original_commit, before any reservation',
  'exception':'index_payloads.IndexRejected: standalone readonly ledger snapshot required',
  'actual_call_chain':['index_only_entry.dispatch_index_only:162','published_revalidation.approved_records:200','generate:182','validate_request:82','original_commit:55'],
  'registry_first_entry':first,'request_binding':record['request'],'snapshot_binding':request['ledger_snapshot'],
  'established':'bound(snapshot) completed SHA check, then at least one of -wal/-shm/-journal existed; CLI exited 1.',
  'not_captured':['which sidecar(s)','sidecar creation time/size/content and before/after baseline'],
  'read_only_audit_caveat':'Both earlier v0.2 collector and this audit/collector open WAL-mode snapshots using mode=ro/query_only rather than immutable=1. Such read-only SQLite connections can create or touch WAL/SHM sidecars. A snapshot main-file hash match is not evidence of absent filesystem side effects. Existing evidence does not identify which operation created the sidecar; do not claim this audit was proven filesystem-write-free.',
  'no_remediation':'No sidecar removed, no snapshot rewritten, no registry changed, no C/E patch, no second runtime/deployment attempted.'}
 put(out/'BLOCKER.json',blocker)
 result={'status':'STOPPED_C_SOURCE_SNAPSHOT_SIDECAR_REJECTED_BEFORE_RESERVE','production_authorized':False,
  'classification_counts':{k:sum(e['kind']==k for e in inventory['entries']) for k in sorted({e['kind'] for e in inventory['entries']})},
  'candidate_sqlite_files':66,'production_ledger_additional':1,'unwritten_bytes':gate['all_unique_unwritten'],
  'collector_tests':binding(H/'collector_tests/RESULT.json'),'collector_test_count':6,
  'package_manifest':binding(H/'package/FILES.json'),'registered_files':len(registered),'deployed_files_including_manifest':len(registered)+1,
  'C_E_unchanged_count':len(verification),'C_plan':binding(H/'package/inputs/c_plan.json'),'C_request':binding(H/'package/inputs/c_request.json'),
  'deployment':binding(H/'DEPLOY_RESULT.json'),'controller_exit':exit_,'C_exit':cr,
  'controller_duration_seconds':(exit_['finished_ns']-exit_['started_ns'])/1e9,
  'C_duration_seconds':(cr['finish_ns']-cr['start_ns'])/1e9,'Linux_link_tests':links,
  'budget_before_index':{k:v for k,v in gate.items() if k!='ledgers'},
  'index':{'status':'NOT_CREATED','reservations':0,'commits':0,'allocated_product_bytes':0},
  'E':{'status':'NOT_RUN','reservations':0,'h5_created':False,'observed_targets':None,'expected_from_frozen_input':load(H/'LOCAL_BINDINGS.json')['counts']},
  'production':{'before':before,'after':after,'business_records_equal':True},
  'test_scheduler':final['scheduler'],'test_reservations':final['test_reservations'],'test_artifacts':final['test_artifacts'],
  'test_root_allocation_observation_bytes':final['test_allocated_bytes'],'allocation_observation_scope':'Measured before writing FINAL.json; not an exact post-final inventory.',
  'blocker':blocker,'no_retry':True,'no_cleanup':True,'no_scene_conversion':True,'original_scene_new_reservations':0}
 put(out/'RESULT.json',result)
 text=f'''# Batch6 index → AutoBot isolated attempt v0.3

Status: STOPPED before index reservation. No production authorization or recovery occurred.

## Budget collector

The first missing-schema file is `{inventory['first_missing_schema_path']}`. Its actual schema is the C thin batch-control registry, not the capacity ledger. All 66 inventoried isolation SQLite files plus production were explicitly classified using schema, registered configs, backup provenance and actual test receipts. Full per-path evidence is in CLASSIFICATION_TABLE.json and BUDGET_INVENTORY.json. No missing-table exception is silently ignored.

Classification including production: {json.dumps(result['classification_counts'])}. Genuine new reserve() rows in historical working copies remain counted; only exact inherited rows are excluded. The known 900 GB SYNTHETIC_NO_FILE negative fixture is not a physical capacity commitment. Genuine obligations remain counted even with the service exited. Current included unsettled count is 12, total unwritten {gate['all_unique_unwritten']:,} B.

Six local collector cases passed. Four hard gates passed before reserve: free {gate['free']:,} B; projected realtime {gate['projected_realtime_free']:,} B; projected completion {gate['projected_completion_free']:,} B. Stage details preserve cap/fixed/committed/reserved/future/next fields in RESULT.json. Static test ceiling remains 1,370,619,904 B within 4 GiB; assembled package before manifest is 14,253,799 logical B, within the unchanged 256 MiB metadata allowance.

## Actual execution

One deployment: 45 files including FILES.json. All 28 C/E source files match previous frozen versions. Six local collector tests and both actual Linux E.no_link_realpath symlink/hardlink rejection tests passed. Windows junction is not applicable, not reported passed.

C actual CLI exited 1 after {result['C_duration_seconds']:.9f} s at published_revalidation.original_commit:55, `standalone readonly ledger snapshot required`. The registry starts with batch2's record-2; its request binds `{request['ledger_snapshot']['path']}` SHA `{request['ledger_snapshot']['sha256']}`. The main file passed the binding hash check, then at least one SQLite sidecar existed. This is a pre-reservation source-validation rejection, not an index or H5 generation success. Which sidecar and its history were not captured; no new investigation or repair was run after this failure.

Controller PID {exit_['identity']['pid']}, start ticks {exit_['identity']['start_ticks']}, actual OS exit 1, duration {result['controller_duration_seconds']:.9f} s. Native C PID {cr['identity']['pid']}, start ticks {cr['identity']['start_ticks']}. AutoBot was NOT RUN; 24 anchors/859 targets/21 eligible ego/24 sdc are frozen expectations only, not observed gate results. No scene conversion or original scene reservation occurred.

## Accounting and retained state

Test ledger: 0 reservations, 0 artifacts. Test scheduler PID {final['scheduler']['original']['pid']} was identity-checked and normally SIGTERM-stopped once after the worker exited; exit {final['scheduler']['exit_code']}. No failed reservation was closed or fake-zero committed. Root allocation observation {final['test_allocated_bytes']:,} B was before FINAL.json; exact post-final allocation is not claimed. All files retained.

Production before/after canonical business SHA `{before['business_sha256']}` is equal; counts {json.dumps(before['counts'])}; PID/start ticks remain 893054/629264735. Both original HELD rows are unchanged. No production service control, production writes, batch7, Wayformer, full H5, training or automatic retry.

## Required disclosure / remaining blocker

The v0.2 collector and this audit/collector use SQLite mode=ro plus query_only on snapshots, not immutable=1. A read-only WAL-mode SQLite connection can create/touch sidecars; therefore a main-file hash match and no SQL writes do NOT prove no filesystem side effects. No before/after sidecar inventory was recorded. The exception proves a sidecar existed at validation time, but cannot attribute its creation to a particular call. This possible collector side effect is disclosed, not hidden as a C/data defect. Nothing was deleted or changed to bypass the check; no further attempt was made. Resolution and any new run require a new decision.

This result does not validate the new index→native AutoBot connection or the PRODUCTION recovery chain.
'''
 with (out/'REPORT.md').open('x',encoding='utf-8') as f:f.write(text)
 put(H/'HANDOFF.json',{'status':result['status'],'production_authorized':False,'result':binding(out/'RESULT.json'),'report':binding(out/'REPORT.md'),'blocker':binding(out/'BLOCKER.json'),'package_manifest':binding(H/'package/FILES.json')})
 manifest={p.relative_to(H).as_posix():sha(p) for p in H.rglob('*') if p.is_file()}
 put(H/'SHA256_MANIFEST.json',manifest)
 print(json.dumps({'handoff':binding(H/'HANDOFF.json'),'result':binding(out/'RESULT.json'),'report':binding(out/'REPORT.md'),'manifest':binding(H/'SHA256_MANIFEST.json'),'files':len(manifest),'status':result['status']},ensure_ascii=False))
if __name__=='__main__':main()
