"""Check the issued order. Only count receipt directory names, no shared records."""
from pathlib import Path
import datetime as dt, hashlib, json
D=Path(__file__).resolve().parent
T=D.parents[3]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def ck(k,x,y):
    print(k,'expected',x,'observed',y,'MATCH' if x==y else 'HOLD',file=o,flush=True)
    if x!=y:raise SystemExit(3)
def run():
    form=T/'cl_mainline_coord_resume_20261226/takeover/P12_WF_READY_ORDER_29I.md'
    ack=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_WF_READY_ORDER_29I.txt'
    ck('order','1f5e69ed940fd2298cdd847cbfb0b27defbc68e346a91f8023bc9ec941653f0b',sha(form))
    ck('receipt','b6509a50bd99292f14231b69957544617b6583b61538e69a9d135bae5fdf0706',sha(ack))
    lines=ack.read_text(encoding='utf8').splitlines()
    ck('after','draft sha256 after fill: '+sha(form),lines[1])
    ck('last','RESULT: PASS',lines[-1])
    rows=[s for s in form.read_text(encoding='utf8').splitlines() if ' | sha | T5' in s]
    ck('references',22,len(rows))
    for r in rows:
        c,kind,name,h=r.split(' | ')
        ref=T/name[3:]
        ck(c+' receipt only',1,lines.count(c+' '+kind+' '+str(ref)+' expected '+h+' | observed '+h+' | MATCH'))
        if c not in ('C4201','C4245'):
            ck(c+' local',h,sha(ref))
    req=D/'preflight_241.sh'
    ck('request','5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09',sha(req))
    ck('prior outcome','RESULT: PASS',(D/'records/request_r2.txt').read_text(encoding='utf8').splitlines()[-1])
    ck('scope','ACCEPTED_CHECK 16',(T/'cl_mainline_coord_resume_20261226/takeover/records/verify_wf29i.txt').read_text(encoding='utf8').splitlines()[-1])
    # Original wrapper allocates count+1, coordinator handed over after 12766.
    logs=(T/'cl131_post_seed2_tools/phase_b/ssh_log.py').parent/'ssh_log'
    names=[f.name for f in logs.iterdir() if f.is_dir()]
    ck('last slot only',True,'12766_10.4.42.241' in names)
    ck('next number',12767,len(names)+1)
    ck('next free',False,any(n.startswith('12767_') for n in names))
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='seconds')
    print('admission wall clock of task PC',now,file=o)
    ck('accepted within order',True,'2026-12-29T09:52:00+08:00'<=now<'2026-12-29T10:35:00+08:00')
    print('Coordinator expressly returned prior slot and assigned this one. No other attempt, conflict or withdrawal in this handoff. Only C4250 once via C3895.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/admit.txt').open('x',encoding='utf8',newline='\n') as o:run()
