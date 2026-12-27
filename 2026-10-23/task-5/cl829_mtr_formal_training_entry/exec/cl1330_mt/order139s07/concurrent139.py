"""Single-server schedule. 08 F is independent of C. No terminal collection."""
import os,json,time,sys
from pathlib import Path
from supervisor import need,read,sha,enc,HOME,G,A,RUN,dest
import terminal07 as old,closed08 as c,current08 as live
P=c.NEXT
F='0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439'
PRIOR=c.ORIG['07'][-1]
ENV='a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034'
BOX=Path('/mnt/wd/thsxw')/c.RUN
def ok_admin():
    old.guard()
    need(not os.path.lexists(old.OLD/'cold/certificate/RUNTIME_END.json'))
    for d in (P,old.B,old.BASE,old.RES,old.JOB,HOME/'MT_CL1330_TRACE_07'):
        need(not any(os.path.lexists(d/k) for k in ('HOLD','COMMON_STOP')))
    read(old.RES/'issue08.once',c.ISSUE)
    read(P/'release.json',c.REL)
    read(P/'code/PACKAGE.sha256',c.PACKAGE)
    z=json.loads(read(P/'START.json',c.START))
    need(z['parent']==4021607 and z['run']==c.RUN and z['package']==c.PACKAGE)
    need(z['site']['plan']['paths']==dict(hot=str(BOX/'hot'),cold=str(BOX/'cold'),audit=str(P/'audit')))
    need(read(old.JOB/'EXIT')==b'0\n' and read(old.JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+PRIOR.encode())
    read(old.B/'START',old.AUTH)
    read(P/'formal.json',F)

def main08(role):
    ok_admin()
    f=json.loads(read(P/'formal.json',F))
    need(f['counts']==[5858,3150786] and [x['rc'] for x in f['stages']]==[0,0])
    if role=='formal':return f,F
    need(role=='certificate' and read(P/'EXIT')==b'0\n')
    data=read(P/'CLOSED.json')
    z=json.loads(data)
    c.validate_close(z)
    need(z['exception']==json.loads(read(P/'release.json',c.REL))['exception'])
    need(z['arms']['formal']==f and z['arms']['certificate']==json.loads(read(P/'certificate.json')))
    need(z['end']>json.loads(read(P/'START.json',c.START))['time_ns'])
    return z['arms']['certificate'],sha(data)

def transition():
    for key in ('HOLD','COMMON_STOP'):need(not os.path.lexists(P/key))
    if os.path.lexists(P/'EXIT'):
        need(read(P/'EXIT')==b'0\n' and (P/'CLOSED.json').is_file())
        return 'returned'
    for phase in ('certificate_produce','certificate_original_readback'):
        p=P/(phase+'.exit')
        if p.exists():need(json.loads(read(p))['rc']==0)
    if any(os.path.lexists(P/k) for k in ('CLOSED.json','certificate_produce.exit','certificate_produce.done',
                                          'certificate_original_readback.task')):
        return 'transition'
    return None

def state():
    moved=transition()
    if moved:return moved
    try:live.active()
    except (ValueError,FileNotFoundError,ProcessLookupError):
        moved=transition()
        if moved:return moved
        # The original parent can reap C before writing its exit record.
        # Only absence/zombie with the real parent still in charge can wait.
        need(live.boot()==live.BOOT and json.loads(read(P/'PARENT'))==4021607)
        q=Path('/proc/4021607')
        z=(q/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(q.stat().st_uid==1000090 and z[0] not in (b'Z',b'X') and int(z[19])==1141562446)
        proc=Path('/proc/3217429')
        if proc.exists():
            try:
                z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
                need(proc.stat().st_uid==1000090 and int(z[19])==1142361740 and int(z[1])==4021607
                     and z[0] in (b'Z',b'X'))
            except (FileNotFoundError,ProcessLookupError):pass
        return transition() or 'transition'
    return 'active'

# Same input, menu and row order. CL1138 s08_move/move_count.py:20-22
# ed0d77d458036b4ed130d18b129bdbceb9455f2e767c89f4576849ddcd3c79ba
# M1_M5_CHECK_02.txt:37-49 39bed2ab7f4a0e7b215d062f49474274071a878b2981705307be5fb83accf505
LIMITS=((750,447736),(1500,862783),(2250,1278746),(3000,1676084),
        (3750,2080472),(4500,2453054),(5250,2831483),(5858,3150786))
def bound(n,a):
    for end,total in LIMITS:
        if n<end:
            need(a<total)
            return total
    need(n==5858 and a==3150786)
    return a

def enough(s,role,n,cutoff,now):
    if (s,role)==('08','certificate'):return False
    left=3150786-n
    return left>=(540000 if role=='formal' else (1528200 if now<=cutoff else 1800000))

def progress():
    # Same administrative projection as joint139, one handoff sample, never persist keys.
    path=BOX/'cold/certificate/LEDGER.jsonl'
    need(path.resolve(strict=True)==path and path.is_file() and path.stat().st_uid==1000090)
    n=actions=0
    with path.open('rb') as f:
        for line in f:
            if not line.endswith(b'\n'):break
            v=json.loads(line)['n_actions']
            need(type(v) is int and 0<v)
            n+=1;actions+=v
            if n in dict(LIMITS):need(actions==dict(LIMITS)[n])
    need(807<=n<=5858 and 481101<=actions<=3150786)
    return dict(windows=n,actions=actions,charged_to=bound(n,actions),at_ns=time.time_ns())
def prepare(s,role,g,already):
    ok_admin()
    st=state()
    if st=='returned':
        if not already.get('returned'):
            _,already['returned']=main08('certificate')
        return 0,0,st,True
    if st!='active' or (s,role)==('08','certificate') or already.get('near'):
        return 24*G,24576,st,False
    try:
        current=live.resident()
    except (ValueError,FileNotFoundError,ProcessLookupError):
        if state()=='active':raise
        return 24*G,24576,'transition',False
    return 24*G,12288-current,st,True

def ready(s,role,g,proof,already):
    if not proof['ready']:return False
    ok_admin()
    if state()!=proof['c_phase']:return False
    if proof['c_phase']=='returned':
        proof['return_digest']=already['returned']
        return True
    need(proof['c_phase']=='active')
    if 'progress' not in already:already['progress']=progress()
    sample=already['progress']
    proof['c_commit']=sample
    # Do not reuse a sample after a later resource deferral.
    if time.time_ns()-sample['at_ns']>15*10**9:
        already['near']=True
        return False
    if not enough(s,role,sample['charged_to'],g['c_live_until_ns'],time.time_ns()):
        already['near']=True
        return False
    if state()!='active':return False
    try:now=live.resident()
    except (ValueError,FileNotFoundError,ProcessLookupError):
        if state()=='active':raise
        return False
    free=live_free()
    proof.update(last_c_mib=now,last_free_mib=free)
    if free<12288+max(proof['growth'],12288-now)+g['other_gpu_mib']:
        already['near']=True
        return False
    return True
def live_free():
    import subprocess
    return int(subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=memory.free','--format=csv,noheader,nounits'],timeout=10))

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
