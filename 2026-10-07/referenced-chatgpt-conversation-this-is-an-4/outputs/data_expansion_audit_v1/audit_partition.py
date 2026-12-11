"""Cross-host usage audit and label-blind vehicle-day split before any new DB."""
import json,hashlib,csv,math,time
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).absolute().parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial');q.write_text(json.dumps(v,indent=2),encoding='utf-8');q.replace(p)
def key(purpose,x):return hashlib.sha256(('data-expansion-v1-20261011|'+purpose+'|'+x).encode()).hexdigest()
def day(g):return g[:10]+'|'+g.split('_veh-')[1]
def main():
 names=['inventory_old.json','inventory_new.json','inventory_local.json','inventory_local_extra.json','inventory_local_D.json'];inv={n:read(ROOT/n) for n in names};u=read(ROOT/'usage_sources.json');proof=read(ROOT/'model_provenance.json');known=set(proof['mini_training_assets_v1/exclusions.json']['known_mini_parents']);cache=set(u['mini_training']['groups']);old=set(u['old100']['groups']);prior=set(u['prior_confirmation20']['groups']);dev=set(u['dev_plan']['data']['development_groups']);reserved=set(u['reservation']['data']['groups']);allrows=[r for d in inv.values() for r in d['rows']];allg={r['group'] for r in allrows}
 assert len(known)==52 and len(cache)==42 and cache<=known and len(dev)==12 and len(reserved)==3
 assert set(proof['mini_training_assets_v1/exclusions.json']['exclusion_scope'])=={'predictor_train','predictor_dev','early_stopping','hyperparameter_selection','vae_training','z_statistics'}
 restricted=known|cache|old|prior|dev|reserved;forbidden=restricted|allg;days={day(g) for g in forbidden};ledger=[]
 for g in sorted(allg):
  rows=[r for r in allrows if r['group']==g];roles=[]
  for label,s in [('mini_full_historical_scope',known),('decoded1195_cache',cache),('selector_original100',old),('evaluated_old_confirmation20',prior),('D_development12',dev),('existing_sealed_confirmation',reserved)]:
   if g in s:roles.append(label)
  ledger.append(dict(group=g,vehicle_day=day(g),hosts=','.join(sorted({r['host'] for r in rows})),unique_shard_filenames=len({r['filename'] for r in rows}),file_copy_rows=len(rows),roles='|'.join(roles),can_be_new_strictly_unused=(g not in restricted),new_confirmation_certified=(g in reserved),new_training_allowed=False))
 with (ROOT/'recording_ledger.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(ledger[0]));w.writeheader();w.writerows(ledger)
 v4=read(ROOT/'prior_v4_teacher.json');groups=Counter(x['group'] for x in v4['cohort']);correction=dict(new64_scope_overlap_scenes=sum(n for g,n in groups.items() if g in known),scope_overlap_groups={g:n for g,n in groups.items() if g in known},scope_disjoint_scenes=sum(n for g,n in groups.items() if g not in known),scope_disjoint_groups={g:n for g,n in groups.items() if g not in known},D12_scope_overlap_recordings=sorted(dev&known),prior_D_dangerous_episode_recordings_inside_mini_scope=True,numerical_results_unchanged=True,individual_sample_leakage_not_proven=True,full_unseen_frontend_claim_withdrawn=True,reason='42 current decoded-cache parent IDs were incorrectly used instead of broader documented52 historical exclusion IDs',historical_model_sample_binding=proof['mini_training_assets_v1/reference.json']['old_model_sample_binding'],exclusion_contract_sha256=sha(ROOT/'model_provenance.json'))
 write(ROOT/'PROVENANCE_CORRECTION.json',correction)
 overview=dict(hosts={n:dict(raw_shards=d['file_rows'],recordings=d['unique_recordings'],errors=len(d['errors']),raw_DB_opened=False) for n,d in inv.items()},union_recordings=len(allg),mini_recordings_local=len({r['group'] for r in allrows if r['host']=='local_D'}),val_recordings_old=len({r['group'] for r in allrows if r['host']=='old' and r['split_path_hint']=='val'}),raw_copies_not_new_data=True,strictly_unused_existing=sorted(allg-restricted),existing_sealed_confirmation=sorted(reserved),known_mini52=sorted(known),decoded_cache42=sorted(cache),prior_D_development12=sorted(dev),source_file_SHA256={n:sha(ROOT/n) for n in names+['usage_sources.json','model_provenance.json','prior_v4_teacher.json']},confirmation_contents_opened=False,labels_read=False,no_training=True)
 write(ROOT/'inventory_usage_audit.json',overview)
 rows=[];cohorts={};stats=[]
 for city in ['boston','pittsburgh','singapore','vegas_1']:
  catalog=read(ROOT/'archive_catalogs'/f'{city}.json');assert catalog['passed'] and catalog['metadata_only'] and not catalog['raw_member_opened'];rr=catalog['rows'];byday={};rejected=Counter()
  for x in rr:
   if x['group'] in forbidden:rejected['historical_or_existing_recording']+=1;continue
   if x['vehicle_day'] in days:rejected['historical_or_existing_vehicle_day']+=1;continue
   byday.setdefault(x['vehicle_day'],{}).setdefault(x['group'],[]).append(x)
  chosen=sorted(byday,key=lambda d:key('unit|'+city,d))[:25];nsealed=math.ceil(.2*len(chosen));sealed=set(sorted(chosen,key=lambda d:key('partition|'+city,d))[:nsealed]);groupchoices=[]
  for d in chosen:
   group=min(byday[d],key=lambda g:key('recording|'+city,g));member=min(byday[d][group],key=lambda x:key('shard',x['member']));role='sealed_confirmation' if d in sealed else 'ordinary_development';row=dict(member,partition=role,url=catalog['url'],ETag=catalog['ETag'],archive_bytes=catalog['archive_bytes'],catalog_sha256=sha(ROOT/'archive_catalogs'/f'{city}.json'));rows.append(row);groupchoices.append(dict(group=group,vehicle_day=d,partition=role,member=member['member']))
  stats.append(dict(city=city,archive_recordings=catalog['recordings'],candidate_vehicle_days=len(byday),selected=len(chosen),development=len(chosen)-nsealed,sealed=nsealed,rejected_shards=dict(rejected),metadata_only_before_partition=True));cohorts[city]=groupchoices
 assert len({r['group'] for r in rows})==len(rows) and len({r['vehicle_day'] for r in rows})==len(rows)
 assert not {r['group'] for r in rows}&forbidden and not {r['vehicle_day'] for r in rows}&days
 raw=sum(x['bytes'] for x in rows);compressed=sum(x['compressed_bytes'] for x in rows);assert raw<=16*1024**3 and compressed<=10*1024**3,'Predeclared resource cap exceeded'
 selected=dict(version=1,created_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),rows=rows,city_stats=stats,recordings=len(rows),vehicle_days=len(rows),development_groups=sorted(r['group'] for r in rows if r['partition']=='ordinary_development'),sealed_confirmation_groups=sorted(r['group'] for r in rows if r['partition']=='sealed_confirmation'),existing_sealed_confirmation_groups=sorted(reserved),uncompressed_bytes=raw,compressed_bytes=compressed,ordinary_not_danger_enriched=True,raw_payload_not_yet_downloaded=True,labels_not_read=True,partition_before_payload=True,independence_unit='vehicle_day grouping with1 recording/unit',sample_per_recording='1 SHA-selected DB shard',all_existing_groups_excluded=sorted(forbidden),all_existing_vehicle_days_excluded=sorted(days),source_SHA256={n:sha(ROOT/n) for n in ['PROTOCOL.md','audit_partition.py','range_archive.py','inventory_usage_audit.json']},catalog_SHA256={p.name:sha(p) for p in (ROOT/'archive_catalogs').glob('*.json')})
 out=ROOT/'NEW_DATA_PARTITION.json'
 if out.exists():
  previous=read(out);assert previous['rows']==selected['rows'] and previous['source_SHA256']==selected['source_SHA256'];return
 write(out,selected);write(ROOT/'confirmation_reservation_v2.json',dict(new_groups=selected['sealed_confirmation_groups'],existing_groups=sorted(reserved),new_vehicle_days=sorted(r['vehicle_day'] for r in rows if r['partition']=='sealed_confirmation'),models_run=False,labels_read=False,development_access=False,partition_sha256=sha(out)))
 print('AUDIT_AND_PARTITION',len(allg),len(allg-restricted),'SELECTED',len(rows),raw,compressed,'CITY',stats,flush=True)
if __name__=='__main__':main()
