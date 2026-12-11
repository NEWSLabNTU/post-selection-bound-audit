"""Wait on the owned local query completion record, then run the saved sequence.

No remote polling, no retry, no signal, no automation or scheduled job. This is
the current task's sequential supervisor and exits when its child sequence exits.
"""
from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
files=[Path(__file__),C/'continue_stage2_pipeline.py'];before={str(p):sha(p) for p in files};save('stage2_wait.before.json',dict(at=time.time(),scripts=before));rc=1
try:
    donepath=R/'p12_vpn_query.supervisor.after.json'
    while not donepath.exists():time.sleep(10)
    done=json.loads(donepath.read_bytes())
    if done['rc']!=0:
        save('stage2_wait.STOP.json',dict(query_rc=done['rc'],later_steps_started=False));raise SystemExit(done['rc'])
    child=subprocess.run([sys.executable,'-B',str(C/'continue_stage2_pipeline.py')]);rc=child.returncode
finally:
    after={str(p):sha(p) for p in files};save('stage2_wait.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after));assert before==after
raise SystemExit(rc)
