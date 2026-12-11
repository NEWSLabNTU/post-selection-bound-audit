import pathlib,json,hashlib,shutil,collections,subprocess,datetime
R=pathlib.Path('/mnt/evo/thsxw/womd_train');L=R/'cl211_logs'
statuses=json.loads((L/'full_status.json').read_text());rows=[]
for s in statuses:
 shard=s['shard'];log=L/'shards'/shard
 row={k:s.get(k) for k in ('shard','status','samples','scenarios','converted','preprocess_skipped','trajectory_filter_calls','cache_bytes','h5_bytes','file_list_bytes','h5_sha256','file_list_sha256','conversion_seconds','native_write_seconds','reader_seconds','writer_total_seconds','identity_manifest_sha256')}
 row['skip_categories']=dict(collections.Counter(x['type']+': '+x['message'] for x in s.get('exception_details',[])))
 cs=log/'pilot_result.json'; cv=R/'converted_v2'/shard/'conversion_stats.json'
 if cv.exists():row['conversion']=json.loads(cv.read_text())
 root=R/'cache_v2'/('training-'+shard)
 if s['status']=='DONE':
  assert (root/'DONE.json').exists()
  assert sum((root/n).stat().st_size for n in ('0.h5','file_list.pkl'))==s['cache_bytes']
 rows.append(row)
reader=json.loads((L/'full_reader_result.json').read_text()) if (L/'full_reader_result.json').exists() else None
aggregate=dict(collected_at=datetime.datetime.now().astimezone().isoformat(),shards=rows,reader=reader,cache_total_bytes=sum(p.stat().st_size for p in (R/'cache_v2').rglob('*') if p.is_file()),converted_total_bytes=sum(p.stat().st_size for p in (R/'converted_v2').rglob('*') if p.is_file()),free_bytes=shutil.disk_usage('/mnt/evo').free,df=subprocess.check_output(['df','-B1','/mnt/evo'],text=True))
for n in ('full_exit','full_exit_pause_01','full_exit_pause_02','cleanup_result','archive_result','reserve_change'):
 p=L/(n+'.json');aggregate[n]=json.loads(p.read_text()) if p.exists() else None
aggregate['log_hashes']={}
for n in ('cleanup_inventory.json','cleanup_actions.jsonl','archive_source_sha256.txt','archive_inventory.json','archive_destination_verify.log','archive_source_delete.jsonl','df_full.log'):
 p=L/n
 if p.exists():aggregate['log_hashes'][n]=dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
print('DELIVERY '+json.dumps(aggregate))
