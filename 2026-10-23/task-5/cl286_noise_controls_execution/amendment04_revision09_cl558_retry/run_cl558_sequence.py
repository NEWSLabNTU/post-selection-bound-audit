"""CL558: one P2 attempt, then original planned checks in order; stop on any error."""
from pathlib import Path
import datetime,hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
steps=[('p2_check','run_p2_cl558.py',[]),('p2_collection','collect_small_fixture_r1.py',['p2_r1']),('p3_check','run_p3_r1.py',[]),('p3_collection','collect_small_fixture_r1.py',['p3']),('p5_check','run_p5_r1.py',[]),('p6_query','run_p6_query.py',[]),('p7_check','run_p7_r1.py',[])]
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def event(**kw):
    row=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),**kw)
    with (R/'pipeline.events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n');f.flush()
    print(json.dumps(row),flush=True)
inventory=json.loads((R/'P2_CREATION_INVENTORY_RESULT.json').read_bytes())
assert inventory['local_absent'] and inventory['remote_absent']
with (R/'pipeline.events.jsonl').open('x',encoding='utf-8'):pass
before={str(p):sha(p) for p in C.glob('*.py')};save('pipeline.before.json',dict(at=time.time(),scripts=before,steps=steps,inventory_sha256=sha(R/'P2_CREATION_INVENTORY_RESULT.json')));rc=1;completed=[]
try:
    for label,script,args in steps:
        event(phase='starting',step=label,script=script)
        result=subprocess.run([sys.executable,'-B',str(C/'run_saved_local.py'),'--label',label,'--script',str(C/script)]+(['--']+args if args else []))
        event(phase='finished',step=label,rc=result.returncode)
        if result.returncode:
            save('pipeline.STOP.json',dict(step=label,rc=result.returncode,completed=completed,later_steps_started=False));raise SystemExit(result.returncode)
        completed.append(label)
    rc=0;save('pipeline.PASSED.json',dict(completed=completed,P14_started=False))
finally:
    after={p:sha(Path(p)) for p in before};save('pipeline.after.json',dict(at=time.time(),rc=rc,completed=completed,scripts=after,unchanged=before==after));assert before==after
