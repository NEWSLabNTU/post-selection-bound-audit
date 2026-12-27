"""Card and host checks for one order certificate after 08 C has ended and was accepted by 08B.
No second program of this line may run beside it. runtime() and live_gpu() below are the original bytes."""
import os,json
from pathlib import Path
from supervisor import need,read,sha,enc,HOME,G,A,RUN,dest
import terminal07 as old,closed08 as c,accepted08
P=c.NEXT
F=accepted08.F
PRIOR=c.ORIG['07'][-1]
ENV='528745acddd9c0cb8156d2acbad6f33675037c347c5a39820b673a2513e90ad4'
BOX=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/wd/thsxw')/c.RUN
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
    need(z['parent']==37904 and z['run']==c.RUN and z['package']==c.PACKAGE)
    need(z['site']['plan']['paths']==dict(hot=str(BOX/'hot'),cold=str(BOX/'cold'),audit=str(P/'audit')))
    need(read(old.JOB/'EXIT')==b'0\n' and read(old.JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+PRIOR.encode())
    read(old.B/'START',old.AUTH)
    f=json.loads(read(P/'formal.json',F))
    need(f['counts']==[32,584] and [x['rc'] for x in f['stages']]==[0,0])
    need(f['pins']['RUN_IDENTITY.json']=='26870ffed03ceae68274e33ee1660bd540b04ae00a2599a5b24969ef9c048ebe')
    return accepted08.verify(g)

def main08(role,g):
    need(role=='certificate')
    return ok_admin(g),g['supplement']

def prepare(s,role,g,already):
    _,already['returned']=main08(role,g)
    return 0,0,'returned',True

def ready(s,role,g,proof,already):
    if not proof['ready']:return False
    need(proof['c_phase']=='returned' and main08(role,g)[1]==already['returned'])
    proof['return_digest']=already['returned']
    return True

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
