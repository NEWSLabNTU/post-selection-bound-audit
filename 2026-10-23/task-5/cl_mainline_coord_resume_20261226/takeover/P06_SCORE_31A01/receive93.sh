nvidia-smi --help >/dev/null 2>&1 || exit $?
exec 2>/dev/null
set -eu
set -o pipefail
ulimit -c 0
umask 077
cd /
export PYTHONPATH=/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
builtin printf %s '{"control":{"attempt_absent":true,"dev":2065,"inode":46150720,"mode":448,"owner":1000090,"real":"/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/02_s06_score","searchable":true,"writable":true},"host":"newslab-server-241","log":{"dev":2065,"inode":46150717,"length":424414,"real":"/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md","writable":true},"old":{"terminal":{"final_head":{"last":92,"length":424414,"prefix":"454c1a5d7f7ae17c5652e767896416bea7c5dffbc4adc3daf9d31947724a39c0"},"receipt":"45483cbb05a075c55dfe0ce045729f44993447c7610c473c1bee125edc700cb1","station":92}},"pin":"e781ac60f49da0d14cec7aed5112e5e4f614ba0593c11403ea39e28e5664a278","ref":{"a1_identity":"e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35","certificate":{"path":"/home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_certificate_s06/index","sha256":"a133360fe8ad7760cacccb75037f12e82f98b1c381e6ffb231e5a0e916e09487"},"formal":{"path":"/home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s06/index","sha256":"dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed"},"h5":{"mtime_s":1795341705,"path":"/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5","sha256":"b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560","size":50936357525},"seed":20261006},"scope":{"issue":"P06_SCORE_31A01","lease":"9d58ea43fdd94d16cc420ee87f9f089465c60315fd8726049891cd81fd744cb6","purpose":"scoring","seed":20261006,"step":"02_s06_score"}}' | exec ionice -c 2 -n 7 taskset -c 0-7 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -B -c 'import sys, os, json, base64, hashlib, time, stat, types, socket, fcntl, subprocess, shutil, math, traceback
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
BASE={'"'"'purpose'"'"':'"'"'scoring'"'"'}
def journal_tail(prior,final,private_copy,number,formal,certificate):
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
        expected['"'"'certificate_sha256'"'"']=certificate
        need(json.dumps(expected,sort_keys=True).encode()==buf,'"'"'journal event'"'"')
    return tail
def encode(d):
    return (json.dumps(d,ensure_ascii=False,sort_keys=True,separators=('"'"','"'"','"'"':'"'"'),
                       allow_nan=False)+'"'"'\n'"'"').encode('"'"'utf-8'"'"')
def file_digest(path):
    h=hashlib.sha256()
    with path.open('"'"'rb'"'"') as f:
        for b in iter(lambda:f.read(4<<20),b'"'"''"'"'):
            h.update(b)
    return h.hexdigest()
def receive(req,reqsha):
    global stage
    stage='"'"'exit'"'"'
    exit_bytes=(control/'"'"'attempt/EXIT'"'"').read_bytes()
    tag,pin,rc=exit_bytes.decode('"'"'ascii'"'"').strip().split('"'"' '"'"')
    verify((tag,pin,int(rc))==(step,reqsha,0),'"'"'exit'"'"')
    stage='"'"'receipt'"'"'
    primary,backup=Path(req['"'"'destination'"'"']),Path(req['"'"'backup'"'"'])
    ev=[parse(l) for l in (primary/'"'"'ORDER.jsonl'"'"').read_bytes().splitlines()]
    ar=parse((primary/'"'"'ACCESS.json'"'"').read_bytes())
    counts=parse((primary/'"'"'READ_COUNTS.json'"'"').read_bytes())
    after=logbody()
    finalhead=dict(last=ar['"'"'number'"'"'],length=len(after),prefix=sha(after))
    tail=journal_tail(head,finalhead,after,93,fixed['"'"'formal'"'"']['"'"'sha256'"'"'],fixed['"'"'certificate'"'"']['"'"'sha256'"'"'])
    t1,t2=map(parse,tail.splitlines()[-2:])
    copies={}
    failed=[name for location in (primary,backup) for name in os.listdir(location) if name.endswith('"'"'_FAILURE.json'"'"')]
    support=counts['"'"'count'"'"']==2915==len(set(counts['"'"'windows'"'"']))==len(counts['"'"'windows'"'"']) and set(counts['"'"'windows'"'"'])==set(parse(pinned(req['"'"'groups'"'"']['"'"'path'"'"'],req['"'"'groups'"'"']['"'"'sha256'"'"'])))
    adm={}
    for role in ('"'"'formal'"'"','"'"'certificate'"'"'):
        pairs=[]
        for location in (primary,backup):
            root=location/role
            receipt=(root/'"'"'RECEIPT.json'"'"').read_bytes()
            x=parse(receipt)
            verify(x['"'"'status'"'"']=='"'"'passed'"'"' and not os.path.lexists(root/'"'"'INVALID_WINDOWS.json'"'"'),'"'"'invalid'"'"')
            verify(file_digest(root/'"'"'ACTIONS.jsonl'"'"')==x['"'"'actions_sha256'"'"'] and file_digest(root/'"'"'WINDOWS.jsonl'"'"')==x['"'"'windows_sha256'"'"'],'"'"'score copy'"'"')
            pairs.append(sha(receipt))
        copies[role]=tuple(pairs)
        name=role.upper()+'"'"'_RADII'"'"'
        rad=parse((primary/(name+'"'"'_RECEIPT.json'"'"')).read_bytes())
        adm[role+'"'"'_check'"'"']=dict(status=x['"'"'status'"'"'],ledger=x['"'"'ledger_sha256'"'"'],files_verified=True,invalid_absent=True,receipt=pairs[0],
            radius_status=rad['"'"'status'"'"'],radius_ledger=rad['"'"'ledger_sha256'"'"'],radius_input=rad['"'"'scoring_receipt_sha256'"'"'],radius_digest=rad['"'"'radii_sha256'"'"'],
            radius_verified=rad['"'"'radii_sha256'"'"']==file_digest(primary/(name+'"'"'.jsonl'"'"')))
    cp=(primary/'"'"'CERTIFICATE_F3.json'"'"').read_bytes()
    copies['"'"'certificate_f3'"'"']=(sha(cp),file_digest(backup/'"'"'CERTIFICATE_F3.json'"'"'))
    cert=parse(cp)
    complete=cert['"'"'identities_sha256'"'"']==fixed['"'"'a1_identity'"'"'] and cert['"'"'rehearsal_list'"'"'] is False and set(cert['"'"'comparisons'"'"'])=={'"'"'top1_vs_cv'"'"','"'"'minade6_vs_k6'"'"'} and all(x['"'"'computable'"'"'] is True and math.isfinite(x['"'"'mean_mm'"'"']) and math.isfinite(x['"'"'upper_mm'"'"']) for x in cert['"'"'comparisons'"'"'].values())
    stage='"'"'reconcile'"'"'
    state=dict(step=step,seed=scope['"'"'seed'"'"'],purpose=ar['"'"'purpose'"'"'],formal=ar['"'"'formal_sha256'"'"'],cert=ar['"'"'certificate_sha256'"'"'],request=reqsha,external_exit=(tag,pin,int(rc)),observed_exit=True,station=finalhead['"'"'last'"'"'],custody=head['"'"'last'"'"']+1,
        reserved=t1['"'"'number'"'"'],access=ar['"'"'number'"'"'],end=t2['"'"'number'"'"'],closure=t2['"'"'event'"'"'],chain_ok=True,opened=ar['"'"'opened'"'"'],usable=ar['"'"'usable'"'"'],actual_h5=ar['"'"'h5_sha256'"'"'],
        reads=counts['"'"'count'"'"'],distinct=len(set(counts['"'"'windows'"'"'])),support_ok=support,failure_inventory=failed,events=[x['"'"'stage'"'"'] for x in ev],
        write_failures=[f for x in ev for f in x.get('"'"'write_failures'"'"',[])],formal_event_receipt=ev[0]['"'"'receipt_sha256'"'"'],cert_description_complete=complete,copies=copies,gate_pin=gate['"'"'sha256'"'"'],
        outbound=dict(passed_count=int(not failed),sha256=sha(exit_bytes)),**adm)
    job.reconcile(state)
    receipt=publish(control/(step+'"'"'.reconciliation.json'"'"'),encode(dict(archive=state,previous=old['"'"'terminal'"'"']['"'"'receipt'"'"'],head=finalhead,issue=scope['"'"'issue'"'"'],exit=sha(exit_bytes))))
    print(json.dumps(dict(status='"'"'ACCEPTED'"'"',step=step,station=93,primary='"'"'home'"'"',reads=state['"'"'reads'"'"'],distinct=state['"'"'distinct'"'"'],copies=True,events=len(ev),exit=0,tail=base64.b64encode(tail).decode(),final_head=finalhead,receipt=sha(receipt))),flush=True)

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
    verify(req['"'"'formal'"'"']==fixed['"'"'formal'"'"'] and req['"'"'certificate'"'"']==fixed['"'"'certificate'"'"'] and req['"'"'log'"'"']==str(log),'"'"'pair'"'"')
    gate=req['"'"'unlocks'"'"']['"'"'minimum_usability_gate'"'"']
    job=Job()
    job.i=1
    job.fixed=fixed
    job.original={'"'"'request'"'"':request}
    job.archive=[old['"'"'terminal'"'"']]
    job.desk=types.SimpleNamespace(reconcile=reconcile)
    receive(req,reqsha)
except BaseException as e:
    fr=traceback.extract_tb(e.__traceback__)
    print(json.dumps(dict(status='"'"'HOLD'"'"',point=stage,category=type(e).__name__,lines=[f.lineno for f in fr if f.filename=='"'"'<string>'"'"'])),flush=True)
    sys.exit(1)
'
