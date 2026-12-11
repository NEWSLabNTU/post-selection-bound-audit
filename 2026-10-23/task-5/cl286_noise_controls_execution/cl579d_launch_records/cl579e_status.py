from pathlib import Path
import json,datetime,time,hashlib
C=Path(__file__).resolve().parent;R=C/'records';P=C.parent/'amendment04_revision09_cl579a_n_r2c/n_resume_records_cl579a'
stages=[dict(path=str(p),value=json.loads(p.read_bytes())) for p in sorted((P/'stages').glob('*.json'))]
invocations=sorted(P.glob('invocation_*'));latest=invocations[-1]
decisions=sorted(latest.glob('decision_*.json'),key=lambda p:p.stat().st_mtime)
stops=[dict(path=str(p),value=json.loads(p.read_bytes())) for p in latest.glob('STOP_*.json')]
data=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),stages=stages,latest=str(latest),latest_decision=json.loads(decisions[-1].read_bytes()) if decisions else None,stops=stops,supervisor_finished=(R/'cl579e_resume.after.json').exists())
with (R/('cl579e_status_'+str(time.time_ns())+'.json')).open('x') as f:json.dump(data,f,indent=2)
print(json.dumps(data))
