from pathlib import Path
import json,shutil,socket,sys
from datetime import datetime,timezone
r=Path(__file__).resolve().parent
e=r.parents[1]
archive=e/'checkpoint_archive'
short=json.loads((e/'records/nuplan_142_short_20261202_a/short_results.json').read_bytes())
womd=json.loads((e/'records/womd_241_11_publications.json').read_bytes())
n=max(row['bytes'] for row in short['replicas'])
w=max(row['bytes'] for row in womd)
dirs={str(p.relative_to(archive)):len(list(p.glob('*.ckpt'))) for p in archive.glob('**/') if p.is_dir()}
roots=json.loads((e/'formal_preparation_241_20261202/PC_RECEIVER_PREPARATION.json').read_bytes())['entries']
outstanding=sum(40-len(list(Path(x['archive_root']).glob('*.ckpt'))) for x in roots)
overheads=[]
for x in short['replicas']:
    root=e/Path(x['receipt']['path']).parent
    overheads.append(sum(f.stat().st_size for f in root.rglob('*') if f.is_file() and f.stat().st_size!=x['bytes'])+(e/x['sidecar']['path']).stat().st_size)
free=shutil.disk_usage(archive).free
floor=20<<30
result=dict(observed_utc=datetime.now(timezone.utc).isoformat(),host=socket.gethostname(),python=sys.executable,archive_counts=dirs,womd_outstanding=outstanding,womd_largest_observed_bytes=w,womd_payload=outstanding*w,nuplan_largest_observed_bytes=n,nuplan_payload=40*n,short_record_overheads=overheads,nuplan_working_partial_scenario=n,projected_nuplan_record_bytes=40*max(overheads),shared_floor=floor,free=free,after_06_payload_and_floor=free-40*n-floor,joint_payload_margin=free-40*n-floor-outstanding*w,joint_margin_one_partial_and_nuplan_records=free-40*n-floor-outstanding*w-n-40*max(overheads))
(r/'capacity.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='archive_counts'}))

