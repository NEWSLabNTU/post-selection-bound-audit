"""Read own N run files and its recorded PID only; no imports of run code."""
from pathlib import Path
import json,datetime
root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01/cases/N/truth_run_01')
def load(p):return json.loads(p.read_bytes()) if p.is_file() else None
launch=load(root/'launch.json');heartbeat=load(root/'heartbeat.json');terminal=load(root/'terminal.json')
process=None
if launch:
 p=Path('/proc')/str(launch['pid'])
 try:process=dict(stat=(p/'stat').read_text(),cmdline=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode('utf-8','replace'))
 except FileNotFoundError:process=dict(absent=True)
receipts=[]
for p in sorted((root/'journal').glob('*.receipt.json')):
 r=load(p);payload=r.get('payload',{});ack=load(p.with_name(p.name.replace('.receipt.json','.ack.json')))
 receipts.append(dict(role=r.get('role'),status=payload.get('status'),start=payload.get('start'),end=payload.get('end'),acknowledged=ack is not None,receipt_mtime=p.stat().st_mtime))
roles=[]
for p in sorted(root.glob('*.actual.json')):
 r=load(p);roles.append({k:r.get(k) for k in ('role','status','start','end','gets','unique_windows','error')})
with (root/'run.log').open('rb') as f:
 f.seek(0,2);size=f.tell();f.seek(max(0,size-10000));tail=f.read().decode('utf-8','replace')
print(json.dumps(dict(observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),launch=launch,heartbeat=heartbeat,terminal=terminal,process=process,receipts=receipts,roles=roles,log_tail=tail)),flush=True)
