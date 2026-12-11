"""Classify only the captured 66 candidates using existing configs/history."""
import hashlib,json
from pathlib import Path
from budget_inventory import digest,frozen_content,collect
H=Path(__file__).resolve().parent;R=H.parent
P='/mnt/disk1/thsxw/unitraj_av2_v1';ISO=P+'/isolation/'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def filebind(p):return {'path':str(p),'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()}
def bind(e):return {'path':e['path'],'sha256':e['sha256']}
def main():
 a=load(H/'audit/stdout.json');pro=load(H/'provenance/stdout.json')
 ev={e['path']:e for e in a['adjacent_evidence']}
 ev.update({e['path']:{**e,'content':json.loads(e['text']) if e['path'].endswith('.json') else e['text']} for e in pro['files']})
 rows=a['candidates'];prod=a['production'];pr={r['token']:r for r in prod['reservations']};pa={r['artifact_id']:r for r in prod['artifacts']}
 keys=('token','task_id','stage','component','output_root','created_unix_ns')
 def inherited(d):
  for r in d.get('reservations',[]):
   if r['token'] in pr:assert all(r[k]==pr[r['token']][k] for k in keys),(d['path'],r['token'])
  for r in d.get('artifacts',[]):
   if r['artifact_id'] in pa:assert r==pa[r['artifact_id']],(d['path'],r['artifact_id'])
 def base(d):return {'path':d['path'],'schema_sha256':digest(d['schema']),'metadata_sha256':digest(d['metadata']),'evidence':[filebind(H/'audit/stdout.json')], 'excluded_reservations':{},'excluded_artifacts':{}}
 pe=base(prod);pe.update(kind='AUTHORITY',reason='Sole production config binds this ledger; no production rows excluded.');pe['evidence'].append(bind(a['production_config']))
 entries=[pe]
 for i,d in enumerate(rows):
  e=base(d);path=d['path'];tables=set(d['table_names']);configs=[x for x in a['adjacent_evidence'] if isinstance(x['content'],dict) and x['content'].get('ledger_path')==path]
  if configs:
   cfg=configs[0]['content'];meta={r['key']:r['value'] for r in d['metadata']};assert json.loads(meta['config_json'])['project_root']==cfg['project_root']
   e.update(kind='AUTHORITY',reason='Registered adjacent config ledger_path exactly matches; persisted config project identity matches. All own reservations remain counted regardless of service exit.');e['evidence']+=list(map(bind,configs))
  elif i in (2,6,10,12):
   receipt=ev[str(Path(path).parent).replace('\\','/')+'/reports/source_snapshot.json']
   assert receipt['content']['binding']['path']==path
   inherited(d);assert all(r['token'] in pr for r in d['reservations']);assert all(r['artifact_id'] in pa for r in d['artifacts'])
   e.update(kind='SNAPSHOT',reason='Explicit read-only production backup receipt; inherited reservation identities/artifacts match production, whose current rows are authoritative.');e['evidence'].append(bind(receipt))
  elif 23<=i<=34:
   res=ev[ISO+'task_D_held_preserving_gate_recovery_v0_12_tests_attempt1/RESULT.json'];assert res['content']['status']=='PASS'
   src=R/'task_D_v0_12_held_preserving_gate_recovery/code/run_three_exception_tests.py'
   e.update(kind='MUTATION_FIXTURE',reason='Recorded cold-backup boundary fixtures; source inserts negative-extra-token or mutates a bound row directly, never grants real writer capacity. Original commitments counted in production.');e['evidence'] += [bind(res),filebind(src)]
  elif i in (18,19,35,36,37,52,53,62,63):
   inherited(d);assert all(r['token'] in pr for r in d['reservations']);assert all(r['artifact_id'] in pa for r in d['artifacts'])
   if i in (35,36,37):
    e['evidence'] += [bind(ev[ISO+'task_D_missing_root_close_recovery_v0_9/cold_backup_pre_v1_4/COLD_BACKUP_MANIFEST.json']),bind(ev[ISO+'task_D_missing_root_close_recovery_v0_9/code/prepare_rehearsal_copy.py'])]
   else:
    e['evidence'] += [filebind(R/'task_D_v0_18_autobot_close_and_continuation_rehearsal/code/server_online_backup.py'),bind(ev[ISO+'task_D_autobot_close_and_rehearsal_v0_18_20261024/code/run_integrated_rehearsal_attempt2.py'])]
    for n in ('task_D_v0_22_c17_20261024_1405','task_D_v0_24_binding_20261024'):
     if n in path:e['evidence'].append(bind(ev[ISO+n+'/server_results/FINAL_RESULT.json']))
   e.update(kind='SNAPSHOT',reason='Cold/online production backup or immutable packaged copy / rehearsal working copy; every reservation has exact production identity, every artifact equals original production row; no new task reservation. Current production owns the obligation.')
  elif i in (39,41,43,45,47,49,55,57,59):
   casepath=path.rsplit('/',1)[0];plan=ev[casepath+'/plan.json'];result=ev[casepath+'/RESULT.json'];p=plan['content'];rr=result['content']
   assert p['budget_database']==path
   e.update(kind='WORKING_COPY',reason='Recorded test budget ledger; count genuine new reserve() rows even after hard-stop dispatcher exit. Exclude only proven copied production rows or explicit SYNTHETIC_NO_FILE injection.')
   e['evidence'] += [bind(plan),bind(result)]
   upstream=path.split('/cases/')[0];e['evidence'].append(bind(ev[upstream+'/package/code/c17_services.py']))
   inherited(d)
   for row in d['reservations']:
    if row['token'] in pr:e['excluded_reservations'][row['token']]=digest(row)
    else:
     # The case receipt records the actual unchanged C reserve call and persistent token.
     assert rr.get('persisted_reservation_row')==row,(path,'missing actual reserve receipt')
     assert rr['real_reserve_receipt']['token']==row['token']
   for row in d['artifacts']:
    if row['artifact_id'] in pa:e['excluded_artifacts'][row['artifact_id']]=digest(row)
    elif row['artifact_id']=='synthetic-budget-load':
     assert p['synthetic_stage_exhausted'] and row['component']=='SYNTHETIC_NO_FILE' and row['actual_allocated_bytes']==900000000000
     e['excluded_artifacts'][row['artifact_id']]=digest(row)
    else:raise ValueError('unknown artifact '+path)
  elif i in (20,21,22,38,40,42,44,46,48,50,51,54,56,58,60,61):
   assert tables=={'admissions','approvals','batches','charges','events','gate_records','metadata','sqlite_sequence'}
   e.update(kind='NON_CAPACITY_CONTROL',reason='C thin_batch_control BatchRegistry admission/gate/charge schema, not LedgerScheduler reservation database; known rehearsal separates batch_database from budget_database. No reservations schema is expected here, not silently skipped.')
   e['evidence'].append(filebind(R/'task_C_v1_2/code/thin_batch_control.py'))
   for n in ('task_D_v0_22_c17_20261024_1405','task_D_v0_24_binding_20261024'):
    if n in path:e['evidence'].append(bind(ev[ISO+n+'/server_results/FINAL_RESULT.json']))
   if i in (20,21,22):e['evidence'].append(bind(ev[ISO+'task_D_autobot_close_and_rehearsal_v0_18_20261024/code/run_integrated_rehearsal_attempt2.py']))
  else:raise ValueError('UNCLASSIFIED '+path)
  if e['kind'] in ('SNAPSHOT','MUTATION_FIXTURE','NON_CAPACITY_CONTROL'):e['frozen_content_sha256']=digest(frozen_content(d))
  e['audit_index']=i;entries.append(e)
 data={d['path']:d for d in [prod,*rows]};result=collect(entries,list(data),reader=lambda p:data[p])
 out={'schema':'task-d-finite-budget-inventory-v1','production_authorized':False,'captured_server_ns':a['server_ns'],
      'first_missing_schema_path':rows[20]['path'],'entries':entries,'audit_result':result,
      'new_test_ledger_rule':'Add only this attempt exact cfg path once it exists; copied source_snapshot is not authority and excluded via original proven source binding.'}
 with (H/'BUDGET_INVENTORY.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print(json.dumps({'classified':len(rows),'kinds':{k:sum(e['kind']==k for e in entries) for k in sorted({e['kind'] for e in entries})},'unwritten':result['unwritten'],'unsettled':sum(r['state'] in ('ACTIVE','HELD') for r in result['reservations'])}))
if __name__=='__main__':main()
