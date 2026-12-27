"""Card and host checks for the 08 order certificate, after 08 C has ended and was accepted by 08B.
runtime() and live_gpu() below are the original bytes."""
import os,json
from pathlib import Path
from supervisor import need,read,sha,enc,HOME,G,A,RUN,dest
import terminal07 as old,closed08 as c,accepted08,share
P=c.NEXT
F=accepted08.F
PRIOR=c.ORIG['07'][-1]
ENV='a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034'
BOX=Path('/mnt/wd/thsxw')/c.RUN
def ok_admin(g):
    old.guard()
    need(not os.path.lexists(old.OLD/'cold/certificate/RUNTIME_END.json'))
    # The 08 folder is left out here: its one known mark is checked by accepted08.
    for d in (old.B,old.BASE,old.RES,old.JOB,HOME/'MT_CL1330_TRACE_07'):
        need(not any(os.path.lexists(d/k) for k in ('HOLD','COMMON_STOP')))
    read(old.RES/'issue08.once',c.ISSUE)
    read(P/'release.json',c.REL)
    read(P/'code/PACKAGE.sha256',c.PACKAGE)
    z=json.loads(read(P/'START.json',c.START))
    need(z['parent']==4021607 and z['run']==c.RUN and z['package']==c.PACKAGE)
    need(z['site']['plan']['paths']==dict(hot=str(BOX/'hot'),cold=str(BOX/'cold'),audit=str(P/'audit')))
    need(read(old.JOB/'EXIT')==b'0\n' and read(old.JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+PRIOR.encode())
    read(old.B/'START',old.AUTH)
    f=json.loads(read(P/'formal.json',F))
    need(f['counts']==[5858,3150786] and [x['rc'] for x in f['stages']]==[0,0])
    need(f['pins']['RUN_IDENTITY.json']=='00291c7ae09c1d60bcb75ce437beae851c48ae293fc8e6ba1a9399978baa36ea')
    return accepted08.verify(g)

def main08(role,g):
    need(role=='certificate')
    return ok_admin(g),g['supplement']

def prepare(s,role,g,already):
    _,already['returned']=main08(role,g)
    already['rule']=share.rule(s,g)
    more=already['rule'][1]-1
    return more*16*G,more*share.EACH,'returned',True

def ready(s,role,g,proof,already):
    proof['other'],proof['room_for']=already['rule']
    if not proof['ready']:return False
    need(proof['c_phase']=='returned' and main08(role,g)[1]==already['returned'])
    proof['return_digest']=already['returned']
    return share.rule(s,g)==already['rule']

