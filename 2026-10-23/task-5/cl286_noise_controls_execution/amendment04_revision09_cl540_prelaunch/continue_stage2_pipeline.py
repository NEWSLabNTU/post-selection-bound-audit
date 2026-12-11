"""Sequential CL540 remaining checks; stop on the first nonzero exit, no retries.

Start only after the user-authorized VPN resume query has exited successfully.
This pipeline never launches P14 or any formal preflight/truth operation.
"""
from pathlib import Path
import datetime,hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records'
steps=[('p12_resumed_parser','parse_p12_p9_resumed_result.py',[]),
 ('p13_query','run_p13_query_r1.py',[]),('p13_parser','parse_p13_r1.py',[]),
 ('p2_check','run_p2.py',[]),('p2_collection','collect_small_fixture.py',['p2']),
 ('p3_check','run_p3.py',[]),('p3_collection','collect_small_fixture.py',['p3']),
 ('p5_check','run_p5_r1.py',[]),('p6_query','run_p6_query.py',[]),('p7_check','run_p7.py',[])]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def event(**kw):
    row=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),**kw)
    with (R/'stage2_pipeline.events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n');f.flush()
    print(json.dumps(row),flush=True)
assert json.loads((R/'p12_p9_vpn_resume_query.exit.json').read_bytes())['rc']==0
assert json.loads((R/'p12_p9_vpn_resume.after.json').read_bytes())['rc']==0
with (R/'stage2_pipeline.events.jsonl').open('x',encoding='utf-8') as f:pass
before={str(p):sha(p) for p in C.glob('*.py')};save('stage2_pipeline.before.json',dict(at=time.time(),scripts=before,steps=steps))
rc=1;completed=[]
try:
    for label,script,args in steps:
        event(phase='starting',step=label,script=script)
        argv=[sys.executable,'-B',str(C/'run_saved_local.py'),'--label',label,'--script',str(C/script)]+(['--']+args if args else [])
        done=subprocess.run(argv)
        event(phase='finished',step=label,rc=done.returncode)
        if done.returncode:
            save('stage2_pipeline.STOP.json',dict(step=label,rc=done.returncode,completed=completed,later_steps_started=False));raise SystemExit(done.returncode)
        completed.append(label)
    rc=0;save('stage2_pipeline.PASSED.json',dict(completed=completed,fullscale_rehearsal_started=False))
finally:
    after={p:sha(Path(p)) for p in before};save('stage2_pipeline.after.json',dict(at=time.time(),rc=rc,completed=completed,scripts=after,unchanged=before==after));assert before==after
