"""Card and host checks for the 07 order certificate. It rests on 07's own accepted ledgers and its own formal order arm only.
Of 08 it needs one fact: the production processes of 08 C have ended. How 08 C ended, 08B and the 08 number decide nothing here
but the room on the card (share.py). runtime() and live_gpu() below are the original bytes."""
import os,json
from pathlib import Path
from supervisor import need,read,sha,enc,HOME,G,A,RUN,dest
import terminal07 as old,closed08 as c,retired,share
P=c.NEXT
PRIOR=c.ORIG['07'][-1]
ENV='a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034'
def settled():
    old.guard()
    need(not os.path.lexists(old.OLD/'cold/certificate/RUNTIME_END.json'))
    for d in (old.B,old.BASE,old.RES,old.JOB,HOME/'MT_CL1330_TRACE_07'):
        need(not any(os.path.lexists(d/k) for k in ('HOLD','COMMON_STOP')))
    need(read(old.JOB/'EXIT')==b'0\n' and read(old.JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+PRIOR.encode())
    read(old.B/'START',old.AUTH)
    # 08 C: the recorded parent and producer are gone, nothing else runs out of that folder, and the launcher has written its end.
    z=json.loads(read(P/'START.json',c.START))
    need(z['parent']==4021607 and z['run']==c.RUN)
    need(retired.gone(4021607,1141562446) and retired.gone(3217429,1142361740) and not retired.running(P/'code'))
    need(os.path.lexists(P/'EXIT'))
    # Kept in the start record for disclosure only.
    return {n:sha(read(P/n)) if os.path.lexists(P/n) else None for n in ('EXIT','HOLD','CLOSED.json')}

def main08(role,g):need(False)

def prepare(s,role,g,already):
    already['c_end']=settled()
    already['rule']=share.rule(s,g)
    more=already['rule'][1]-1
    return more*16*G,more*share.EACH,'ended',True

def ready(s,role,g,proof,already):
    proof['other'],proof['room_for']=already['rule']
    proof['c_end']=already['c_end']
    if not proof['ready']:return False
    need(proof['c_phase']=='ended' and settled()==already['c_end'])
    return share.rule(s,g)==already['rule']

