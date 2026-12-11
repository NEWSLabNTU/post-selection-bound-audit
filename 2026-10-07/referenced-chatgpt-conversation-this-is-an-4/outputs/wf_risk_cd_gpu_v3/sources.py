"""Hash only queue-needed raw shards/maps; no extra labels/confirmation content."""
from common import *
def main():
 register();prep=ROOT.parent/'wf_risk_cd_v2/D_preparation';m=read(prep/'manifest.json');assert m['preparation_complete'] and not m['confirmation_content_access'];queue=read(prep/'queue.json');assert len(queue)==453
 raw=Path('/root/autodl-tmp/nuplan_confirmation_v1_1/databases');maps=Path('/root/autodl-tmp/confirmation_assets_v1/maps');files=[];seen=set()
 for x in queue:
  p=Path(x['database']);assert p.stem.rsplit('_',2)[0] in m['development_recordings'] and x['group'] not in m['confirmation_groups'];assert p.resolve().is_relative_to(raw.resolve())
  if p in seen:continue
  seen.add(p);st=p.stat();assert st.st_size==x['database_bytes'] and st.st_mtime_ns==x['database_mtime_ns'];files.append(dict(source=str(p),relative='inputs/databases/'+p.relative_to(raw).as_posix(),bytes=st.st_size,mtime_ns=st.st_mtime_ns,sha256=sha(p),kind='development_database',group=x['group']))
 for p in [maps/'nuplan-maps-v1.0.json']+sorted(maps.glob('*/*/map.gpkg')):
  st=p.stat();files.append(dict(source=str(p),relative='inputs/maps/'+p.relative_to(maps).as_posix(),bytes=st.st_size,mtime_ns=st.st_mtime_ns,sha256=sha(p),kind='static_vector_map'))
 for name in ['manifest.json','queue.json','database_sources.json','SQL_access_audit.json','prior_attempt_exclusion.json','confirmation_reservation.json','exclusion_inventory.json','technical_metadata_errors.json']:
  p=prep/name;st=p.stat();files.append(dict(source=str(p),relative='D_preparation/'+name,bytes=st.st_size,mtime_ns=st.st_mtime_ns,sha256=sha(p),kind='frozen_metadata'))
 write(ROOT/'STAGING_MANIFEST.json',dict(passed=True,files=files,total_bytes=sum(x['bytes'] for x in files),source_queue_sha256=sha(prep/'queue.json'),metadata_registration=m['registration'],development_groups=m['development_recordings'],reserved_confirmation_groups=m['confirmation_groups'],no_confirmation_DBs=True,labels_not_queried=True,original_mtime_restored_only_on_new_copy=True));print('RAW_SOURCE_HASHES_READY',len(files),sum(x['bytes'] for x in files),flush=True)
if __name__=='__main__':main()
