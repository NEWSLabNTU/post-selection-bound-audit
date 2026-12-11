"""Local-only inventory of already collected evidence. No server calls or approvals."""
import datetime, hashlib, json, pathlib
from readonly_bindings_local_v01 import R,O,h,write,js
def load(p):return json.loads(pathlib.Path(p).read_text(encoding='utf-8-sig'))
def main():
    target=O/'delivery'
    if target.exists():raise RuntimeError('delivery directory exists; preserve it')
    second=O/'runtime_read_02'
    s1=load(O/'SSH_RESULT.json');s2=load(second/'SSH_RESULT.json')
    files=load(O/'RETRIEVED_FILE_MANIFEST.json')+load(second/'RETRIEVED_FILE_MANIFEST.json')
    bypath={x['path']:x for x in files}
    events=load(O/'EVENTS.json')+load(second/'EVENTS.json')
    consistency=load(second/'A_CONSISTENCY.json');bindings=load(second/'RUNTIME_BINDINGS.json')
    target.mkdir();write(target/'FINALIZER_SOURCE.py',pathlib.Path(__file__).read_bytes())
    local_sources=[]
    for rel in [
       'task_D_v0_14_ego_gate_readonly_diagnosis/HANDOFF.json',
       'task_D_v0_14_ego_gate_readonly_diagnosis/reports/REASSESSMENT_RUN.json',
       'task_D_v0_14_ego_gate_readonly_diagnosis/evidence/READONLY_REASSESSMENT_RESULT.json',
       'task_D_v0_13_stale_socket_restart_and_gate_failure/config/GATE_ONLY_RECOVERY_PLAN.json',
       'task_D_v0_13_stale_socket_restart_and_gate_failure/config/GATE_ONLY_RECOVERY_APPROVAL.json',
       'task_D_v0_18_autobot_close_and_continuation_rehearsal/HANDOFF.json',
       'task_D_v0_18_autobot_close_and_continuation_rehearsal/reports/RESULT.json',
       'task_D_batch6_recovery_glue_v0_3/delivery/MISSING_ITEMS.json',
       'task_D_batch6_recovery_glue_v0_3/code/recovery_glue.py']:
        source=R/rel
        if not source.is_file():local_sources.append(dict(path=str(source),status='ABSENT'));continue
        b=source.read_bytes();dst=target/'local_existing_evidence'/rel;write(dst,b)
        local_sources.append(dict(path=str(source),local_copy=str(dst),sha256=h(b),source_target_equal=h(dst.read_bytes())==h(b)))
    def obj(path):
        f=bypath.get(path)
        if f is None:return None
        b=pathlib.Path(f['local_path']).read_bytes()
        if h(b)!=f['sha256']:raise RuntimeError('retrieved file hash differs')
        data=json.loads(b)
        return dict(source_path=path,local_path=f['local_path'],sha256=f['sha256'],bytes=len(b),schema=data.get('schema') if isinstance(data,dict) else None,top_level_keys=list(data) if isinstance(data,dict) else None,raw=data)
    root='/mnt/disk1/thsxw/unitraj_av2_v1'
    run=root+'/runtime/task_D_train_s02_continuation_v0_27'
    planpath=root+'/code/task_D_continuation_v0_27/config/MACHINE_PLAN_V0_27.json'
    approvalpath=root+'/code/task_D_continuation_v0_27/config/PRODUCTION_APPROVAL.json'
    historical=[]
    for n in range(2,6):
        bid=f'train-s02-batch-{n:04d}';p=run+'/'+bid
        ac=obj(p+'/ACCEPTED_BATCH.json');approval=obj(approvalpath);plan=obj(planpath)
        record=dict(batch_id=bid,plan=plan,approval=approval,accepted_receipt=ac,gate_result=obj(p+'/autobot.result.json'),scene_receipt=obj(p+'/dispatch.result.json'),checks={})
        if ac:
            raw=ac['raw']
            for k in ('manifest','index'):
                record[k]=obj(raw[k]['path'])
                record['checks'][k+'_retrieved_hash_matches_accepted']=bool(record[k] and record[k]['sha256']==raw[k]['sha256'])
            record['checks']['accepted_status_batch_plan']=raw.get('status')=='PASS' and raw.get('batch_id')==bid and raw.get('plan_sha256')==plan['sha256']
            record['checks']['original_approval_plan']=approval['raw'].get('approved') is True and approval['raw'].get('plan_sha256')==plan['sha256']
            record['checks']['gate_receipt_matches_accepted']=record['gate_result']['sha256']==raw['autobot_receipt']['sha256']
        record['schema_note']='Original objects retained. No task-d-completed-batch-binding-v1 envelope created; this is an evidence inventory, not a new approval/acceptance.'
        historical.append(record)
    firstbase=root+'/runtime/task_D_train_s02_batch_0001_v0_7_attempt2'
    first=dict(batch_id='train-s02-batch-0001',plan=obj(firstbase+'/package/config/FIRST_BATCH_PLAN.json'),approval=obj(firstbase+'/package/config/FIRST_BATCH_APPROVAL.json'),index=obj(firstbase+'/results/batch_index.json'),manifest=obj(root+'/data/scenarionet/train-s02-batch-0001/production_manifest.json'),original_state=obj(firstbase+'/state.json'),original_gate_report=obj(root+'/data/h5/train-s02-batch-0001-autobot-sample-gate-recovery-v0-12/gate_report.json'))
    correction=[obj(x['path']) for x in files if 'task_D_ego_gate_readonly_reassessment_v0_14/attempt2/' in x['path'] and x['path'].endswith('.json')]
    first['raw_correction_objects']=correction
    first['local_correction_evidence']=[x for x in local_sources if 'v0_14' in x['path'] or 'v0_18' in x['path']]
    first['schema_differences']=['No original ACCEPTED_BATCH object with status=PASS,batch_id,plan_sha256,manifest,index was found in the bounded first-batch runtime and correction evidence.', 'Original controller state is FAILED_NO_CONTINUATION; the later gate reported 7/8 under the original predicate.', 'Later read-only reassessment uses its own schema and reports frozen training targets 292/292, expected ego training targets 7/7, scene SDC identity 8/8; it is not relabeled as an original production gate PASS.', 'glue validate_completed_prefix requires a normalized task-d-completed-batch-binding-v1 plus an accepted receipt with the above fields; raw legacy objects do not directly satisfy that envelope.']
    historical.insert(0,first)
    # Keep raw original schemas separate from concise evidence inventory.
    js(target/'HISTORICAL_RAW_OBJECTS.json',historical)
    table=[]
    for r in historical:
        q={k:{z:v.get(z) for z in ('source_path','local_path','sha256','bytes','schema','top_level_keys')} for k,v in r.items() if isinstance(v,dict) and 'source_path' in v}
        table.append(dict(batch_id=r['batch_id'],objects=q,checks=r.get('checks'),schema_differences=r.get('schema_differences'),schema_note=r.get('schema_note')))
    js(target/'HISTORICAL_OBJECT_DIRECTORY.json',table)
    js(target/'LOCAL_SOURCE_COPIES.json',local_sources)
    comparisons=[]
    for f in files:
        actual=h(pathlib.Path(f['local_path']).read_bytes())
        comparisons.append(dict(source=f['path'],local=f['local_path'],source_sha256=f['sha256'],local_sha256=actual,equal=actual==f['sha256'],expected_sha256=f.get('expected_sha256'),expected_matches=f.get('hash_matches'),read_stat_stable=f.get('stable')))
    js(target/'SOURCE_TARGET_HASH_VERIFICATION.json',comparisons)
    if not all(x['equal'] for x in comparisons):raise RuntimeError('copy verification failed')
    a_sources=[e for e in events if e['kind']=='frozen_input']
    js(target/'SOURCE_INPUT_BINDINGS.json',dict(frozen_sources=a_sources,binder_path=str(O/'code/frozen_bind_runtime_rows.py'),binder_sha256=h((O/'code/frozen_bind_runtime_rows.py').read_bytes()),runtime_tables=bindings,consistency=consistency))
    state={k:[e for e in events if e['kind']==k] for k in ('registered_service','registered_service_unavailable','disk','business_summary')}
    js(target/'OBSERVED_STATE.json',state)
    cfiles=[x for x in comparisons if 'cl51b_idx_a1' in x['source'] or '/train-s02-batch-0006/c_' in x['source'] or x['expected_sha256']=='38df0452d50d9b0d497095c8d022441416e311d3bd34d49c166cf2e0dd4b6282']
    js(target/'B04_EXISTING_SOURCE_BINDINGS.json',dict(files=cfiles,registry_scope='ISOLATION_ONLY_UNCHANGED',source_213_risk_accepted=False,production_approval_created=False,scene_rehash_performed=False))
    missing=[dict(id='B02_FIRST_BATCH_NORMALIZED_ACCEPTANCE',status='RAW_LEGACY_SCHEMA_DIFFERENCE',details=first['schema_differences']),dict(id='B02_NORMALIZED_ENVELOPES',status='NOT_CREATED_BY_READONLY_COLLECTION',details='Original 2-5 accepted objects and all referenced small artifacts retrieved; no new acceptance/approval envelopes were generated.'),dict(id='B03_PRODUCTION_REGISTRY_AND_213_RISK',status='OUTSIDE_THIS_READONLY_AUTHORIZATION',details='Retained ISOLATION registry and original tokens unchanged. Risk decision and production authorization are not made.'),dict(id='B05_DEPLOYMENT_AND_APPROVAL',status='NOT_PERFORMED',details='No deployment, production approval or startup.'),dict(id='T01_NATIVE_INTEGRATION',status='NOT_RUN',details='This task collected evidence only; no validation experiment, SDK conversion or H5 execution.')]
    if s2['exit_code'] or consistency['missing'] or consistency['field_mismatches']:missing.insert(0,dict(id='B01',status='INCOMPLETE',details=consistency))
    js(target/'MISSING_FIELDS.json',missing)
    js(target/'READ_SCOPE_AND_EXECUTION.json',dict(first=s1,second=s2,first_failure='Local wrapper incorrectly equated recordings with DB shards, before any shard DB opened; retained unchanged.',correction='Unchanged binder; count assertion corrected to require each DB member belong to exactly one recording. 436 recordings span 4052 registered shards. No source algorithm changed.',server_write_attempts='None requested by collection; Python audit hook rejects filesystem mutation; SQLite connections mode=ro/query_only.',server_actions=['nvidia-smi','registered process stat/cmdline','statvfs','read-only existing ledger SQL','existing small evidence reads','one read per frozen DB member'],no_production_execution=True,ssh_sessions_ended=True))
    summary=dict(status='READONLY_EVIDENCE_COLLECTED_WITH_LEGACY_SCHEMA_GAPS',runtime=dict(rows=s2['bound_rows'],recordings=sum(b['recordings'] for b in bindings),shard_dbs=s2['db_members_completed'],batch_files=s2['batch_files'],a_consistency=consistency),retrieved_files=len(files),source_target_sha_mismatches=sum(not x['equal'] for x in comparisons),batch2_5_checks={r['batch_id']:r['checks'] for r in historical[1:]},missing_fields=missing,production_decision='NOT_MADE',ssh_ended=True)
    js(target/'RESULT.json',summary)
    # Generated report is factual and points to full raw schemas/hashes.
    report='''# One-shot read-only recovery bindings\n\nNo production approval, source registry, risk acceptance, server file, test, conversion, H5, close-held, deployment or service control was created/executed. SSH sessions have ended.\n\n## Runtime bindings\n\nThe unchanged frozen binder was executed against the frozen A/dispatch inputs. The 436 recordings span 4,052 DB shards, not 436 DB files. Each shard was read once with mode=ro and query_only=ON. The first collection stopped before DB reads because its wrapper had incorrectly asserted one DB per recording; that record remains preserved.\n\nSee SOURCE_INPUT_BINDINGS.json for 14 complete table paths/SHA, source SHA, row counts, exact frozen-order preservation and A timestamp-digest checks. Per-DB read-before/read-after stat and read durations are in runtime_read_02/db_evidence. No original DB was downloaded or whole-DB SHA recomputed. DB stat agreement is an observation, not historical immutability proof.\n\n## Historical completion objects\n\nBatches 2-5 retain original ACCEPTED_BATCH objects, approved original plan/approval, manifest/index and gate receipts. All exact source bytes are retained and hashes checked. HISTORICAL_OBJECT_DIRECTORY.json contains paths, schemas and keys; HISTORICAL_RAW_OBJECTS.json contains the original JSON objects without normalization.\n\nBatch 1 retains its original FAILED_NO_CONTINUATION state and original gate failure, plus separate read-only corrected reassessment (292/292 training targets, 7/7 expected ego targets, 8/8 scene SDC). This collection does not fabricate an original PASS, combine schemas into a new accepted receipt, or issue a task-d-completed-batch-binding-v1 envelope. The remaining glue schema mismatch is listed in MISSING_FIELDS.json.\n\n## Batch 6 retained sources\n\nThe two C runtime source JSONs, original failure receipt, already-existing SQLite snapshot, ISOLATION_REGISTRY and records 2-6 were retrieved/hash-checked. The snapshot was not newly generated. The registry remains ISOLATION; no production registry or acceptance of the 213-scene historical-source limitation was created. No scene files were rehashed.\n\n## Current observation\n\nOBSERVED_STATE.json preserves local receive time, server time, registered scheduler identity/endpoint, free space, unsettled reservations and an explicitly defined canonical business-record digest. It is not a startup approval or a claim of historical digest equivalence under another canonicalization. No ledger RPC was called.\n\n## Raw execution and gaps\n\nRoot ssh.stdout.jsonl/ssh.stderr and runtime_read_02 equivalents are raw outputs. Each SSH_RESULT.json records exit status/timing. READ_SCOPE_AND_EXECUTION.json distinguishes the completed small-evidence phase from the first wrapper error and the later completed DB read. Missing initial batch_index path under the scene root was not recreated: the original index was retrieved from the actual runtime results/batch_index.json path.\n\nNo validation experiment or production recovery was run. Remaining decisions are returned to the parent, not approved by this report.\n'''
    write(target/'REPORT.md',report.encode())
    manifest=[dict(path=str(f.relative_to(O)),bytes=f.stat().st_size,sha256=h(f.read_bytes())) for f in sorted(O.rglob('*')) if f.is_file()]
    js(target/'ALL_FILES_SHA256.json',manifest)
    handoff=dict(status=summary['status'],result=dict(path=str(target/'RESULT.json'),sha256=h((target/'RESULT.json').read_bytes())),manifest=dict(path=str(target/'ALL_FILES_SHA256.json'),sha256=h((target/'ALL_FILES_SHA256.json').read_bytes())),runtime_bindings=dict(path=str(second/'RUNTIME_BINDINGS.json'),sha256=h((second/'RUNTIME_BINDINGS.json').read_bytes())),missing=dict(path=str(target/'MISSING_FIELDS.json'),sha256=h((target/'MISSING_FIELDS.json').read_bytes())),no_production_authority=True,ssh_ended=True)
    js(target/'HANDOFF.json',handoff)
    print(json.dumps(dict(handoff=handoff,handoff_sha256=h((target/'HANDOFF.json').read_bytes()),counts=dict(files=len(manifest),retrieved=len(files),runtime_rows=s2['bound_rows'])),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
