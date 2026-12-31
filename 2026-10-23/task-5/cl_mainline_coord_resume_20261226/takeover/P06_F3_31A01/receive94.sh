nvidia-smi --help >/dev/null 2>&1 || exit $?
exec 2>/dev/null
set -eu
set -o pipefail
ulimit -c 0
umask 077
cd /
export PYTHONPATH=/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s07/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
builtin printf %s '{"control":{"attempt_absent":true,"dev":2065,"inode":46150905,"mode":448,"owner":1000090,"real":"/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/03_s07_f3","searchable":true,"writable":true},"desk":{"purpose":"minimum_usability_gate","windows":795},"host":"newslab-server-241","log":{"dev":2065,"inode":46150717,"length":425060,"real":"/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md","writable":true},"old":{"terminal":{"final_head":{"last":93,"length":425060,"prefix":"2cbdaefc6a21426fc4465fabfd2bed0d4fe2147c0aa42543ca77b32590ebf4c5"},"receipt":"703cb0f6ee77e1b5b8871e1e89c3be1c520fe4286406213ac2e919d4dc340435","station":93}},"pin":"e6d99628cbfcd03ca20683c34f25827db3196341e9ab0a583ee1df605744529e","primary":"home","ref":{"a1_identity":"e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35","formal":{"path":"/home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s07/index","sha256":"cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0"},"h5":{"mtime_s":1795341705,"path":"/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5","sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","size":50936357525},"seed":20261007},"scope":{"issue":"P06_F3_31A01","lease":"9222cd62c21126261845f7257395f5bcf0f507f38faa5bc21ec7eccdc9ec36b8","purpose":"minimum_usability_gate","seed":20261007,"step":"03_s07_f3"}}' | exec ionice -c 2 -n 7 taskset -c 0-7 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -B -c 'import sys, os, json, base64, hashlib, time, stat, types, socket, fcntl, subprocess, shutil, math, traceback
from pathlib import Path
stage='"'"'material'"'"'
def verify(v,reason):
    if not v: raise ValueError(reason)
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(b):return json.loads(b)
def pinned(f,pin):
    b=Path(f).read_bytes()
    verify(sha(b)==pin,'"'"'identity'"'"')
    return b
def publish(f,b):
    with f.open('"'"'xb'"'"') as t:
        verify(t.write(b)==len(b),'"'"'publish'"'"')
        t.flush()
        os.fsync(t.fileno())
    r=f.read_bytes()
    verify(r==b,'"'"'readback'"'"')
    return r
def logbody():
    with log.open('"'"'rb'"'"') as fd:
        fcntl.flock(fd,fcntl.LOCK_SH)
        st=os.fstat(fd.fileno())
        verify((st.st_dev,st.st_ino)==(sl['"'"'dev'"'"'],sl['"'"'inode'"'"']),'"'"'station journal'"'"')
        return fd.read()
STEPS=('"'"'01_s06_f3'"'"','"'"'02_s06_score'"'"','"'"'03_s07_f3'"'"','"'"'04_s07_score'"'"')
F='"'"'minimum_usability_gate'"'"'
H='"'"'[0-9a-f]{64}'"'"'
import re
class Hold(Exception): pass
def need(ok,k):
    if not ok: raise Hold(k)
def digest(x):return type(x) is str and re.fullmatch(H,x) is not None
def projection(x):
    need(set(x)=={'"'"'passed_count'"'"','"'"'sha256'"'"'} and type(x['"'"'passed_count'"'"']) is int and x['"'"'passed_count'"'"']>=0 and digest(x['"'"'sha256'"'"']),'"'"'export'"'"')
    return x['"'"'passed_count'"'"'],x['"'"'sha256'"'"']
def reconcile(i,ref,r):
    score=i%2==1
    use='"'"'scoring'"'"' if score else F
    need(r['"'"'step'"'"']==STEPS[i] and r['"'"'seed'"'"']==ref['"'"'seed'"'"'] and r['"'"'purpose'"'"']==use and r['"'"'formal'"'"']==ref['"'"'formal'"'"']['"'"'sha256'"'"'] and r['"'"'cert'"'"']==(ref['"'"'certificate'"'"']['"'"'sha256'"'"'] if score else None),'"'"'identity'"'"')
    need(r['"'"'external_exit'"'"']==(STEPS[i],r['"'"'request'"'"'],0) and digest(r['"'"'request'"'"']) and r['"'"'observed_exit'"'"'] is True,'"'"'exit'"'"')
    number=r['"'"'station'"'"']
    need(type(number) is int and number>0 and r['"'"'custody'"'"']==number==r['"'"'reserved'"'"']==r['"'"'access'"'"']==r['"'"'end'"'"'] and r['"'"'chain_ok'"'"'] is True,'"'"'log'"'"')
    need(r['"'"'opened'"'"'] is True and r['"'"'usable'"'"'] is True and r['"'"'actual_h5'"'"']==ref['"'"'h5'"'"']['"'"'sha256'"'"'] and r['"'"'closure'"'"']=='"'"'closed'"'"','"'"'opened'"'"')
    need(r['"'"'reads'"'"']==r['"'"'distinct'"'"']==(2915 if score else 795) and r['"'"'support_ok'"'"'] is True,'"'"'count'"'"')
    need(r['"'"'failure_inventory'"'"']==[],'"'"'failure'"'"')
    if score:
        need(r['"'"'events'"'"']==['"'"'formal_committed'"'"','"'"'formal_radii_completed'"'"','"'"'certificate_committed'"'"','"'"'certificate_f3_committed'"'"'] and r['"'"'write_failures'"'"']==[],'"'"'events'"'"')
        for role in ('"'"'formal'"'"','"'"'certificate'"'"'):
            z=r[role+'"'"'_check'"'"']
            need(z['"'"'status'"'"']=='"'"'passed'"'"' and z['"'"'ledger'"'"']==ref[role]['"'"'sha256'"'"'] and z['"'"'files_verified'"'"'] is True and z['"'"'invalid_absent'"'"'] is True,'"'"'receipt.'"'"'+role)
            need(z['"'"'radius_status'"'"']=='"'"'passed'"'"' and z['"'"'radius_ledger'"'"']==z['"'"'ledger'"'"'] and z['"'"'radius_input'"'"']==z['"'"'receipt'"'"'] and digest(z['"'"'radius_digest'"'"']) and z['"'"'radius_verified'"'"'] is True,'"'"'radius.'"'"'+role)
            need(z['"'"'receipt'"'"']==r['"'"'copies'"'"'][role][0],'"'"'pair.'"'"'+role)
        need(r['"'"'formal_event_receipt'"'"']==r['"'"'formal_check'"'"']['"'"'receipt'"'"'],'"'"'formal_event'"'"')
        need(r['"'"'cert_description_complete'"'"'] is True,'"'"'certificate_f3'"'"')
    else:
        need(r['"'"'passed'"'"'] is True and r['"'"'registered_comparisons_valid'"'"'] is True and r['"'"'split'"'"']=='"'"'dev'"'"' and r['"'"'identity'"'"']==ref['"'"'a1_identity'"'"'] and r['"'"'constructed'"'"'] is False and r['"'"'rehearsal_list'"'"'] is False,'"'"'f3'"'"')
    for role in (('"'"'formal'"'"','"'"'certificate'"'"','"'"'certificate_f3'"'"') if score else ('"'"'f3'"'"',)):
        pair=r['"'"'copies'"'"'][role]
        need(len(pair)==2 and digest(pair[0]) and pair[0]==pair[1],'"'"'copies.'"'"'+role)
    projection(r['"'"'outbound'"'"'])

class Job:
    def reconcile(self,r):
        """Only after external exit, using the authenticated original record."""
        self.desk.reconcile(self.i,self.fixed,r)
        need(r['"'"'station'"'"']>self.archive[-1]['"'"'station'"'"'] and
             r['"'"'request'"'"']==sha(self.original['"'"'request'"'"']), '"'"'same closed step'"'"')

def need(ok,msg):
    verify(ok,msg)
def digest2(b):return sha(b)
BASE={'"'"'purpose'"'"':'"'"'minimum_usability_gate'"'"'}
def recover(path,payload):
    if not os.path.lexists(path):
        return publish(path,payload)
    return pinned(path,sha(payload))
def journal_tail(prior,final,private_copy,number,formal):
    """Only the actual trusted log custodian may supply/see this private buffer.
    Compare the original bytes without newline conversion. No log open or append.
    """
    offset=prior['"'"'length'"'"']
    need(type(number) is int and number==prior['"'"'last'"'"']+1==final['"'"'last'"'"'] and
         type(offset) is int and 0<=offset<len(private_copy)==final['"'"'length'"'"'] and
         digest2(private_copy[:offset])==prior['"'"'prefix'"'"'] and
         digest2(private_copy)==final['"'"'prefix'"'"'],'"'"'journal identity'"'"')
    tail=private_copy[offset:]
    purpose=BASE['"'"'purpose'"'"']
    title=f'"'"'\n## 第 {number} 条（CL829 MTR，{purpose}）\n'"'"'.encode()
    need(tail.startswith(title),'"'"'reservation heading'"'"')
    rows=tail[len(title):].split(b'"'"'\n'"'"')
    need(len(rows)==3 and rows[-1]==b'"'"''"'"','"'"'only one completed append'"'"')
    for buf,kind in zip(rows,('"'"'reserved_before_open'"'"','"'"'closed'"'"')):
        row=json.loads(buf)
        need(type(row['"'"'timestamp'"'"']) is str and row['"'"'timestamp'"'"'],'"'"'timestamp'"'"')
        expected=dict(number=number,timestamp=row['"'"'timestamp'"'"'],event=kind,purpose=purpose,
                      split='"'"'dev'"'"',formal_sha256=formal)
        need(json.dumps(expected,sort_keys=True).encode()==buf,'"'"'journal event'"'"')
    return tail
def encode(d):
    return (json.dumps(d,ensure_ascii=False,sort_keys=True,separators=('"'"','"'"','"'"':'"'"'),
                       allow_nan=False)+'"'"'\n'"'"').encode('"'"'utf-8'"'"')
def receive(req,reqsha):
    global stage
    stage='"'"'exit'"'"'
    exit_bytes=(control/'"'"'attempt/EXIT'"'"').read_bytes()
    tag,pin,rc=exit_bytes.decode('"'"'ascii'"'"').strip().split('"'"' '"'"')
    verify((tag,pin,int(rc))==(step,reqsha,0),'"'"'exit'"'"')
    stage='"'"'receipt'"'"'
    primary,backup=Path(req['"'"'destination'"'"']),Path(req['"'"'backup'"'"'])

    D,Bdir=primary,backup
    plan=desk
    q=req
    base=desk
    j=parse
    failure_inventory=[n for location in (D,Bdir) for n in os.listdir(location) if n.endswith('"'"'_FAILURE.json'"'"')]
    P=(D/'"'"'F3.json'"'"').read_bytes()
    B=(Bdir/'"'"'F3.json'"'"').read_bytes()
    ar=(D/'"'"'ACCESS.json'"'"').read_bytes()
    count=(D/'"'"'READ_COUNTS.json'"'"').read_bytes()
    A,C,F=map(j,(ar,count,P))
    groups=F['"'"'comparisons'"'"']
    registered_comparisons_valid=set(groups)=={'"'"'top1_vs_cv'"'"','"'"'minade6_vs_k6'"'"'} and all(t['"'"'computable'"'"'] is True and math.isfinite(t['"'"'mean_mm'"'"']) and math.isfinite(t['"'"'upper_mm'"'"']) and t['"'"'passed'"'"']==(t['"'"'mean_mm'"'"']<0 and t['"'"'upper_mm'"'"']<0) for t in groups.values()) and F['"'"'passed'"'"']==all(t['"'"'passed'"'"'] for t in groups.values())
    support_ok=(C['"'"'count'"'"']==len(C['"'"'windows'"'"'])==len(set(C['"'"'windows'"'"']))==F['"'"'read_windows'"'"']==plan['"'"'windows'"'"'] and F['"'"'identities_sha256'"'"']==fixed['"'"'a1_identity'"'"']==q['"'"'identities_sha256'"'"'] and F['"'"'purpose'"'"']==base['"'"'purpose'"'"'] and F['"'"'formal_sha256'"'"']==fixed['"'"'formal'"'"']['"'"'sha256'"'"'] and F['"'"'rehearsal_list'"'"'] is False and F['"'"'constructed'"'"'] is False and A['"'"'expected_sha256'"'"']==fixed['"'"'h5'"'"']['"'"'sha256'"'"'])
    release=dict(step=step,primary=choice['"'"'primary'"'"'],passed=F['"'"'passed'"'"'],reads=C['"'"'count'"'"'],distinct=len(set(C['"'"'windows'"'"'])),copies=P==B,station=A['"'"'number'"'"'])

    after=logbody()
    finalhead=dict(last=A['"'"'number'"'"'],length=len(after),prefix=sha(after))
    tail=journal_tail(head,finalhead,after,94,fixed['"'"'formal'"'"']['"'"'sha256'"'"'])
    t1,t2=map(parse,tail.splitlines()[-2:])
    if registered_comparisons_valid and support_ok and F['"'"'passed'"'"'] is False and P==B and not failure_inventory:
        print(json.dumps(dict(status='"'"'GATE_FAILED'"'"',**release)),flush=True)
        return
    stage='"'"'reconcile'"'"'
    state=dict(step=step,seed=scope['"'"'seed'"'"'],purpose=A['"'"'purpose'"'"'],formal=A['"'"'formal_sha256'"'"'],cert=A['"'"'certificate_sha256'"'"'],request=reqsha,external_exit=(tag,pin,int(rc)),observed_exit=True,station=finalhead['"'"'last'"'"'],custody=head['"'"'last'"'"']+1,
        reserved=t1['"'"'number'"'"'],access=A['"'"'number'"'"'],end=t2['"'"'number'"'"'],closure=t2['"'"'event'"'"'],chain_ok=True,opened=A['"'"'opened'"'"'],usable=A['"'"'usable'"'"'],actual_h5=A['"'"'h5_sha256'"'"'],
        reads=C['"'"'count'"'"'],distinct=len(set(C['"'"'windows'"'"'])),support_ok=support_ok,failure_inventory=failure_inventory,
        passed=F['"'"'passed'"'"'],split=F['"'"'split'"'"'],identity=F['"'"'identities_sha256'"'"'],constructed=F['"'"'constructed'"'"'],rehearsal_list=F['"'"'rehearsal_list'"'"'],registered_comparisons_valid=registered_comparisons_valid,copies={'"'"'f3'"'"':(sha(P),sha(B))},gate_pin=req['"'"'unlocks'"'"']['"'"'minimum_usability_gate'"'"']['"'"'sha256'"'"'],outbound=dict(passed_count=int(F['"'"'passed'"'"']),sha256=sha(exit_bytes)))
    job.reconcile(state)
    receipt=recover(control/(step+'"'"'.reconciliation.json'"'"'),encode(dict(archive=state,previous=old['"'"'terminal'"'"']['"'"'receipt'"'"'],head=finalhead,issue=scope['"'"'issue'"'"'],exit=sha(exit_bytes))))

    print(json.dumps(dict(status='"'"'ACCEPTED'"'"',**release,exit=0,tail=base64.b64encode(tail).decode(),final_head=finalhead,receipt=sha(receipt))),flush=True)
try:
    X2=json.load(sys.stdin.buffer)
    scope=X2['"'"'scope'"'"']
    old=X2['"'"'old'"'"']
    head=old['"'"'terminal'"'"']['"'"'final_head'"'"']
    fixed=X2['"'"'ref'"'"']
    sl=X2['"'"'log'"'"']
    log=Path(sl['"'"'real'"'"'])
    step=scope['"'"'step'"'"']
    control=Path(X2['"'"'control'"'"']['"'"'real'"'"'])
    verify(__debug__ and socket.gethostname().split('"'"'.'"'"')[0]==X2['"'"'host'"'"'],'"'"'host'"'"')
    ctr=X2['"'"'control'"'"']
    st=control.stat()
    verify(control.resolve()==control and st.st_uid==os.geteuid()==ctr['"'"'owner'"'"'] and st.st_dev==ctr['"'"'dev'"'"'] and st.st_ino==ctr['"'"'inode'"'"'] and stat.S_IMODE(st.st_mode)==0o700,'"'"'control'"'"')

    reqsha=X2['"'"'pin'"'"']
    request=pinned(control/'"'"'request.json'"'"',reqsha)
    req=parse(request)
    verify(req['"'"'formal'"'"']==fixed['"'"'formal'"'"'] and '"'"'certificate'"'"' not in req and req['"'"'log'"'"']==str(log),'"'"'pair'"'"')
    gate=req['"'"'unlocks'"'"']['"'"'minimum_usability_gate'"'"']
    job=Job()
    job.i=2
    job.fixed=fixed
    job.original={'"'"'request'"'"':request}
    job.archive=[old['"'"'terminal'"'"']]
    job.desk=types.SimpleNamespace(reconcile=reconcile)
    choice=dict(primary=X2['"'"'primary'"'"'])
    desk=X2['"'"'desk'"'"']
    verify(str(Path(req['"'"'destination'"'"']).name)==step and step==STEPS[2],'"'"'scope'"'"')
    receive(req,reqsha)
except BaseException as e:
    fr=traceback.extract_tb(e.__traceback__)
    print(json.dumps(dict(status='"'"'HOLD'"'"',point=stage,category=type(e).__name__,lines=[f.lineno for f in fr if f.filename=='"'"'<string>'"'"'])),flush=True)
    sys.exit(1)
'
