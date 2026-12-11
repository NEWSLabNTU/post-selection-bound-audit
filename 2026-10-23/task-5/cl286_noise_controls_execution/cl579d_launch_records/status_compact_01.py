from pathlib import Path
import json,datetime,time,hashlib
C=Path(__file__).resolve().parent;R=C/'records';RUN=C.parent/'amendment04_revision09_cl579a_n_r2c/n_resume_records_cl579a'
zone=datetime.timezone(datetime.timedelta(hours=8))
stamp=lambda t:datetime.datetime.fromtimestamp(t,zone).isoformat()
inv=sorted(RUN.glob('invocation_*'))[-1]
stages=[]
for p in sorted((RUN/'stages').glob('*.json')):
 r=json.loads(p.read_bytes());stages.append(dict(event=r['event'],at=stamp(r['at'])))
snapshots=sorted(inv.glob('snapshot_*.json'),key=lambda p:p.stat().st_mtime)
value=None
if snapshots:
 p=snapshots[-1];s=json.loads(p.read_bytes())
 value=dict(path=str(p),saved_at=stamp(p.stat().st_mtime),state=s.get('state'),generation=s.get('launch',{}).get('generation'),terminal=s.get('terminal'),heartbeat=s.get('heartbeat'),receipts=[dict(role=r['receipt']['role'],status=r['receipt']['payload'].get('status'),acknowledged=r.get('ack') is not None) for r in s.get('receipts',[])])
result=dict(observed_at=stamp(time.time()),stages=stages,last_snapshot=value,stops=[str(p) for p in inv.glob('STOP_*.json')],supervisor_finished=(R/'cl579e_resume.after.json').exists(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with (R/('compact_status_'+str(time.time_ns())+'.json')).open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps(result))
