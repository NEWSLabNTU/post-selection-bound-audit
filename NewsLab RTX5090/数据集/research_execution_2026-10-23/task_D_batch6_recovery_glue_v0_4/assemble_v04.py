"""Local mechanical evidence indexing only; never contacts a server."""
import copy
import datetime
import difflib
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
O=Path(__file__).resolve().parent
R=O.parent
OLD=R/'task_D_batch6_recovery_glue_v0_3'
B=R/'task_D_recovery_readonly_bindings_v0_1'
sys.path.insert(0,str(O/'code'))
from bound_io import binding,load_bound,read_bound,sha,write_new
from recovery_glue import validate_completed_prefix,shared
from legacy_first_batch import SCHEMA,KIND

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,v):write_new(p,v);return binding(p)
def original(item):
    assert sha(item['local_path'])==item['sha256']
    return {'path':item['source_path'],'sha256':item['sha256']}

def main():
    d=O/'delivery_final';d.mkdir(exist_ok=False)
    e=d/'evidence_indices';e.mkdir()
    stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
    original_snapshot=[]
    for directory in (OLD/'code',OLD/'tests'):
        original_snapshot.extend(binding(p) for p in sorted(directory.rglob('*')) if p.is_file())
    original_snapshot += [binding(OLD/'delivery/MACHINE_PLAN_CANDIDATE.json'),
                          binding(OLD/'delivery/PENDING_APPROVAL.json')]
    plan=read(OLD/'delivery/MACHINE_PLAN_CANDIDATE.json')
    formal=load_bound(plan['formal_plan']);locations=plan['relocations']
    histpath=B/'delivery/HISTORICAL_RAW_OBJECTS.json';hist=read(histpath)
    indices={}; evidence_inventory=[]
    for row in hist:
        bid=row['batch_id']; loc={}; proof={'batch_id':bid,'created_at':stamp,
          'source':{'kind':'CURRENT_LOCAL_EVIDENCE_INDEX_NOT_HISTORICAL_RECEIPT',
                    'raw_directory':binding(histpath),'original_objects_modified':False}}
        if bid.endswith('0001'):
            proof.update(schema=SCHEMA,evidence_kind=KIND)
            for to,fr in (('plan','plan'),('approval','approval'),('index','index'),('manifest','manifest'),
                          ('original_failure','original_state'),('original_gate_failure','original_gate_report')):
                item=row[fr];proof[to]=original(item);loc[item['sha256']]=item['local_path']
            adopting=hist[1]['plan'];proof['adoption_plan']=original(adopting);loc[adopting['sha256']]=adopting['local_path']
            a=hist[1]['approval'];proof['adoption_approval']=original(a);loc[a['sha256']]=a['local_path']
            reuse=read(adopting['local_path'])['first_batch_reuse']
            for field,ref in (('corrected_result','scene_identity_evidence'),('corrected_gate_evidence','corrected_gate_evidence')):
                proof[field]=reuse[ref]
                loc[proof[field]['sha256']]=str(read_bound(proof[field],locations))
            fid=formal['batches'][0]['identities'];proof['frozen_identities']=fid
            loc[fid['sha256']]=str(read_bound(fid,locations))
            pins={
              'plan':'0ba62da32c67e03dcbcd113f1421a9699fa24d4ddaa13e281565d0f1370bbe55',
              'approval':'fd1a780b3a2e41b088e14bf12fd0b1b19c3e4295fc8a945ee5f1a0ce59866ad8',
              'index':'062ad7d36c087175406615e4b3169a6de340beb159382199dff8dceeb3176843',
              'manifest':'3059b1435b1eb2efc9a7b9256dfba237accb2902c92f581545a66441e3aca919',
              'corrected_result':'f75363b0b5e2d44c5edcada6202d3bc2b8b90e2ad6facf66689b4304d50af569',
              'corrected_gate_evidence':'143fe35057ba7386a1874f34b5f4ea1217b426068fdacd6e72b2116ed8a52079',
              'adoption_plan':'29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47',
              'adoption_approval':'09d2d5b4c2a66efcae85b49e186bf0309ef3f7e0969d8817625db194c7877ee2'}
            for name,digest in pins.items():assert proof[name]['sha256']==digest,(name,proof[name])
        else:
            proof['schema']='task-d-completed-batch-binding-v1'
            for field in ('plan','approval','accepted_receipt','manifest','index','gate_result'):
                proof[field]=original(row[field]);loc[row[field]['sha256']]=row[field]['local_path']
        proof['local_evidence_paths']=loc
        for field,blob in proof.items():
            if isinstance(blob,dict) and set(('path','sha256'))<=set(blob):
                lp=read_bound(blob,loc)
                evidence_inventory.append({'batch_id':bid,'field':field,'original_binding':blob,
                  'local_binding':binding(lp),'future_deployment_path':None})
        indices[bid]=put(e/(bid+'.json'),proof)
    plan['recovery_contract']['completed_batch_evidence']=indices
    plan['completed_batch_evidence']=list(indices.values())
    validate_completed_prefix(plan)
    put(d/'HISTORICAL_INDEX_VALIDATION.json',{'validated_original_records':list(indices),
      'scope':'READ_EXISTING_SMALL_EVIDENCE_ONLY','scene_or_H5_reads':0,
      'batch1_new_historical_acceptance_receipt_created':False,
      'batch1_identity_evidence':'1416 unique index artifact records and 1416 frozen identity rows; original index identity checks retained, no scene re-read'})
    put(d/'EVIDENCE_BINDING_TABLE.json',evidence_inventory)
    runtimepath=B/'runtime_read_02/RUNTIME_BINDINGS.json'
    assert sha(runtimepath)=='ce5a8fa00710854eefc4d6e6f82eaefe2ffc1786df3ce052182b1cf0b5968730'
    runtime=read(runtimepath);checks=[]
    for item,frozen in zip(runtime,formal['batches'][6:]):
        assert item['batch_id']==frozen['batch_id']
        blob={'path':item['path'],'sha256':item['sha256']};rows=load_bound(blob)
        rows=rows['rows'] if isinstance(rows,dict) else rows
        ids=load_bound(frozen['identities'],locations)
        keys=[[x['recording_id'],int(x['actual_anchor_timestamp_us'])] for x in rows]
        assert keys==ids and len(rows)==item['rows']==item['expected_rows']
        assert len({x[0] for x in keys})==item['recordings']
        assert item['timestamp_digest_matches'] is True
        plan['runtime_cbound'][item['batch_id']]=blob
        checks.append({**item,'frozen_identities':frozen['identities'],'local_order_rechecked':True})
    assert len(checks)==14 and sum(x['rows'] for x in checks)==49751 and sum(x['recordings'] for x in checks)==436
    consistency=B/'runtime_read_02/A_CONSISTENCY.json';c=read(consistency)
    assert c['all_A_fields_preserved'] and c['source_order_preserved'] and c['duplicates']==0 and not c['field_mismatches']
    put(d/'RUNTIME_BINDING_VALIDATION.json',{'manifest':binding(runtimepath),'prior_A_comparison':binding(consistency),
      'checks':checks,'anchors':49751,'recordings':436,'server_DB_reads_this_task':0})
    # Local copies locate original bindings; no new production registry is created.
    source=load_bound(plan['index_recovery_source']);retrieved=read(B/'delivery/B04_EXISTING_SOURCE_BINDINGS.json')
    bysha={x['local_sha256']:x['local'] for x in retrieved['files']}
    for name in ('plan','dispatch_spec','failure_receipt','ledger_snapshot','revalidation_registry'):
        blob=source['source'][name]
        if blob['sha256'] in bysha:source['source'][name]=binding(bysha[blob['sha256']])
        read_bound(source['source'][name])
    # Retain the registry binding already frozen in the plan and approval contract.
    source['source']['revalidation_registry']=plan['historical_revalidation_registry']
    plan['index_recovery_source']=put(d/'INDEX_SOURCE_TEMPLATE_EVIDENCE_ONLY.json',source)
    def update_code(value):
        if isinstance(value,list):return [update_code(x) for x in value]
        if isinstance(value,dict):
            if set(('path','sha256'))<=set(value) and Path(value['path']).parent==OLD/'code':
                return binding(O/'code'/Path(value['path']).name)
            return {k:update_code(v) for k,v in value.items()}
        return value
    plan=update_code(plan)
    support=[binding(p) for p in sorted((O/'code').glob('*.py')) if p.name!='production_cli.py']
    plan['controller_support_files']=support
    # Existing dispatcher code does not import legacy validation; existing component support unchanged.
    plan['runtime_binding_manifest']=binding(runtimepath)
    plan['historical_evidence_index_schema']=SCHEMA
    plan['approval_status']='LOCAL_EVIDENCE_WIRED_DEPLOYMENT_REGISTRY_RISK_AND_NATIVE_INTEGRATION_PENDING'
    plan['candidate_only']=True;plan['executable']=False
    assert plan['approved'] is False and plan['production_authorized'] is False
    assert all(v is False for v in plan['authorization'].values())
    assert plan['recovery_contract']['source_213_risk']['accepted'] is False
    plan['recovery_contract']['code_config_scope']=shared(plan).recovery_code_config_scope(plan)
    pb=put(d/'MACHINE_PLAN_CANDIDATE.json',plan)
    pending=read(OLD/'delivery/PENDING_APPROVAL.json')
    pending.update(plan_sha256=pb['sha256'],recovery_contract=plan['recovery_contract'],approved=False,production_authorized=False)
    put(d/'PENDING_APPROVAL.json',pending)
    missing=read(OLD/'delivery/MISSING_ITEMS.json')
    for item in missing['items']:
        if item['id']=='B01':item.update(status='LOCAL_14_TABLES_BOUND',evidence='RUNTIME_BINDING_VALIDATION.json')
        if item['id']=='B02':item.update(status='LOCAL_ORIGINAL_CHAIN_WIRED_WITH_EXPLICIT_LEGACY_BATCH1_KIND',evidence='HISTORICAL_INDEX_VALIDATION.json',note='No native batch1 ACCEPTED_BATCH exists or was fabricated. New envelopes are current evidence indices.')
        if item['id']=='B04':item.update(status='LOCAL_ORIGINAL_SOURCE_FILES_BOUND_PRODUCTION_REGISTRY_STILL_PENDING',bindings=source['source'])
    put(d/'MISSING_ITEMS.json',missing)
    (d/'diff').mkdir()
    for p in sorted((O/'code').glob('*.py')):
        old=OLD/'code'/p.name
        before=old.read_text(encoding='utf-8').splitlines(True) if old.exists() else []
        after=p.read_text(encoding='utf-8').splitlines(True)
        diff=''.join(difflib.unified_diff(before,after,fromfile='v03/'+p.name,tofile='v04/'+p.name))
        if diff:(d/'diff'/(p.name+'.diff')).write_text(diff,encoding='utf-8')
    unchanged=[{**x,'actual_sha256':sha(x['path']),'unchanged':sha(x['path'])==x['sha256']} for x in original_snapshot]
    assert all(x['unchanged'] for x in unchanged)
    put(d/'ORIGINAL_FILES_UNCHANGED.json',unchanged)
    print(json.dumps({'candidate':pb,'historical_indices':5,'runtime_rows':49751,'runtime_recordings':436,'production_authorized':False}))

if __name__=='__main__':main()
