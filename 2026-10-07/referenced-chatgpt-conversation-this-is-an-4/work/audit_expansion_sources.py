"""Official archive directory metadata only; no DB member payload opened."""
import concurrent.futures,hashlib,json,sys,zipfile
from pathlib import Path
R=Path('outputs/data_source_planning_v1');R.mkdir(exist_ok=True)
sys.path.insert(0,str(Path('outputs/data_expansion_audit_v1').resolve()))
from range_archive import RemoteZIP,PATTERN,BASE
def catalog(name):
 p=R/(name+'.json')
 if p.exists():return json.loads(p.read_text())
 try:
  r=RemoteZIP(BASE+'nuplan-v1.1_'+name+'.zip');rows=[]
  with zipfile.ZipFile(r) as z:
   for i in z.infolist():
    m=PATTERN.match(Path(i.filename).name)
    if m:rows.append(dict(group=m.group(1),filename=Path(i.filename).name,bytes=i.file_size,compressed_bytes=i.compress_size))
  v=dict(passed=True,url=r.url,ETag=r.etag,archive_bytes=r.size,network_directory_bytes=r.network_bytes,rows=rows,raw_DB_members_opened=False)
 except Exception as e:v=dict(passed=False,reason=type(e).__name__+': '+str(e))
 p.write_text(json.dumps(v,indent=2),encoding='utf-8');print('METADATA',name,v['passed'],len(rows) if v['passed'] else v['reason'],flush=True)
 return v
def main():
 names=['val','test']+['train_vegas_'+str(i) for i in range(2,7)]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:new=dict(zip(names,ex.map(catalog,names)))
 for city in ['boston','pittsburgh','singapore','vegas_1']:
  new['train_'+city]=json.loads((Path('outputs/data_expansion_audit_v1/archive_catalogs')/(city+'.json')).read_text())
 mini=set(json.loads(Path('outputs/local_source_scope_audit_v3/OFFICIAL_MINI_CATALOG.json').read_text())['recordings'])
 partition=json.loads(Path('outputs/data_expansion_audit_v1/NEW_DATA_PARTITION.json').read_text())
 forbidden=set(partition['all_existing_groups_excluded'])|{r['group'] for r in partition['rows']}
 days=set(partition['all_existing_vehicle_days_excluded'])|{r['vehicle_day'] for r in partition['rows']}
 allgroups=set();allremaining=set();alldays=set();stats={};occurrence={m:[] for m in mini}
 for name,v in new.items():
  if not v['passed']:stats[name]=v;continue
  g={r['group'] for r in v['rows']};overlap=g&mini
  eligible={x for x in g if x not in forbidden and x[:10]+'|'+x.split('_veh-')[1] not in days}
  d={x[:10]+'|'+x.split('_veh-')[1] for x in eligible}
  for m in overlap:occurrence[m].append(name)
  stats[name]=dict(recordings=len(g),DB_shards=len(v['rows']),mini_recording_overlap=len(overlap),archive_GB=v['archive_bytes']/1e9,remaining_recordings=len(eligible),remaining_vehicle_days=len(d),source_url=v['url'],ETag=v['ETag'])
  allgroups|=g;allremaining|=eligible;alldays|=d
 result=dict(stats=stats,unique_recordings=len(allgroups),remaining_recordings=len(allremaining),remaining_vehicle_days=len(alldays),mini_mapping=occurrence,mini_unmapped=sorted(m for m,x in occurrence.items() if not x),catalogs_SHA256={n+'.json':hashlib.sha256((R/(n+'.json')).read_bytes()).hexdigest() for n in names},raw_DB_members_opened=False,labels_read=False,forbidden_scope='mini + all historical184 and associated vehicle-days + current new100 vehicle-days',historic100_one_shard_GB=dict(compressed=partition['compressed_bytes']/1e9,uncompressed=partition['uncompressed_bytes']/1e9),cost_estimate_limitation='past100 mean per chosen shard only, not a quote for full recordings or future targeted sample')
 (R/'SUMMARY.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 print(json.dumps({k:v for k,v in result.items() if k not in ['mini_mapping','catalogs_SHA256']},indent=2),flush=True)
if __name__=='__main__':main()
