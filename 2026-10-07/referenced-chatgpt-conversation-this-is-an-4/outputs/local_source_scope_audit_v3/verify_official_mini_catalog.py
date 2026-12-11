"""Official mini ZIP directory only, never read an archived DB member."""
import sys,json,zipfile,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'data_expansion_audit_v1'))
from range_archive import RemoteZIP,PATTERN
url='https://motional-nuplan.s3.ap-northeast-1.amazonaws.com/public/nuplan-v1.1/nuplan-v1.1_mini.zip'
r=RemoteZIP(url)
with zipfile.ZipFile(r) as z:
 rows=[]
 for info in z.infolist():
  match=PATTERN.match(Path(info.filename).name)
  if match:rows.append(dict(member=info.filename,recording=match.group(1),bytes=info.file_size))
groups={x['recording'] for x in rows}
known=set(json.loads((ROOT.parent/'data_expansion_audit_v1/inventory_usage_audit.json').read_text(encoding='utf-8'))['known_mini52'])
result=dict(url=url,ETag=r.etag,archive_bytes=r.size,last_modified=r.modified,DB_members=len(rows),recordings=sorted(groups),recording_count=len(groups),same_as_audited_mini52=groups==known,official_missing_from_local_audit=sorted(groups-known),local_not_in_official=sorted(known-groups),network_bytes=r.network_bytes,raw_members_opened=False,labels_read=False)
(ROOT/'OFFICIAL_MINI_CATALOG.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
assert groups==known and len(rows)==64 and len(groups)==52
print('OFFICIAL_MINI_CATALOG_PASS',len(rows),'DBs',len(groups),'recordings','directory_bytes',r.network_bytes,'no_DB_members_opened')
