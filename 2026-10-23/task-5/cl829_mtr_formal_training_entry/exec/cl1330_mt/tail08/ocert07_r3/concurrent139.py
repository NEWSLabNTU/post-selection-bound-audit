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

def runtime(s,run,t,stage,binding):
    # Hash pinned build manifest only. Model and input data are checked in their authorized consumers.
    import evidence
    root=RUN[s]
    need((A/'runtime/bin/python').resolve()==A/'runtime/bin/python3.10' and (s=='07' or (root/'s07').resolve()==A))
    pins={};indices={}
    for lineno,line in enumerate(read(P/'code/env.sha256',ENV).decode().splitlines(),1):
        h,f=line.split('  ')
        p=Path(f)
        if p.parent!=root and not any(a in p.parents for a in (A/'full_inputs',A/'runtime',A/'shared')):continue
        need(f not in pins);pins[f]=h;indices[f]=lineno
    need(len(pins)==20728+(s=='08') and sha(enc(pins))==run['site_environment'])
    need(run['gpu']==live_gpu() and run['tf32']==[False,False])
    actual=evidence.runtime(t,run['gpu'],run['site_environment'])
    expected=run['runtime_start']
    for k,v in actual.items():
        if k!='libraries':need(v==expected[k])
    def require_lib(ok,reason,path):
        if not ok:
            from supervisor import publish
            # Classify only already-resident dictionaries. Never open absent libraries for diagnosis.
            e,a=expected['libraries'],actual['libraries']
            counts=dict(expected=len(e),actual=len(a),common_same=0,common_different=0,
                        absent_unlisted=0,absent_pin=0,absent_kind=0,absent_stdlib=0,
                        extra_stdlib=0,extra_other=0)
            for key,val in e.items():
                if key in a:k='common_same' if a[key]==val else 'common_different'
                elif key not in pins:k='absent_unlisted'
                elif pins[key]!=val:k='absent_pin'
                elif '/lib-dynload/' not in key:k='absent_kind'
                else:k='absent_stdlib'
                counts[k]+=1
            for key,val in a.items():
                if key not in e:
                    k='extra_stdlib' if pins.get(key)==val and '/lib-dynload/' in key else 'extra_other'
                    counts[k]+=1
            publish(stage/'LIB_STOP',dict(reason=reason,line=indices.get(path,0),counts=counts))
            need(False)
    import nss07
    key,stamp=binding
    need(s=='07')
    nss07.audit(key,stamp,expected['libraries'],actual['libraries'],pins,stage)
    for p,h in expected['libraries'].items():
        if p==key:continue
        if p in actual['libraries']:require_lib(actual['libraries'][p]==h,'loaded_digest',p)
        else:
            # Validate an original lazy-loaded library at source, without forcing a new import.
            require_lib(p in pins,'absent_unlisted',p)
            require_lib(pins.get(p)==h,'absent_pin',p)
            require_lib('/lib-dynload/' in p,'absent_kind',p)
            require_lib(evidence.sha_file(Path(p))==h,'absent_digest',p)
    for p,h in actual['libraries'].items():
        if p not in expected['libraries']:
            # Permit only pinned non-model stdlib extensions loaded by this administrative caller.
            require_lib(pins.get(p)==h and '/lib-dynload/' in p,'unexpected',p)
    return sha(enc(actual))
def live_gpu():return 'GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
