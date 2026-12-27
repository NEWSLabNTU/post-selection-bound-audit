"""PC custody for the supplementary joint reading of 2026-12-22 (research 11). Import is inert; no command line.
r2 of receive_join.py (2de414bc; its one call, ssh_log #10572, held at schema): program joinx_r2.py, validator
validate_join_r2.py, event folder -joinx-r2. Everything else unchanged.
Derived from receive_stat.py (ede16d0c, run once as ssh_log #10505): same ssh command, 160 s limit, owner-only ACL
(owner_only.py 25a74dce), exclusive event folder as a one-time lock, numbered ssh_log record and response checks.
Changed: the program (joinx.py), its validator (validate_join.py), the authorization record
(ORDER_OWNER_DENSE_T1_JOIN_20261222.md), the event folder name, the response prefix (JOIN), the accepted file name
(joinx.json), the hold fields (joinx.holds()), the registered addendum sent with the request (pinned, as hex), and the
interpreter line: the T1 run's own interpreter with one thread and no CUDA, at nice 19. The event folder lives in
dense_t1_sum beside the earlier ones."""
from pathlib import Path
import datetime
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE=Path(__file__).resolve().parent
DSUM=HERE.parent
T=HERE.parents[2]
ORIG=T/'cl1330_keyan10/t1/exit_custody'
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log'
MAIN=T/'cl_mainline_operations_20261222'
BIND=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/event30/bind241.json'
ADDENDUM=T/('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/'
            'projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md')
EVENT=DSUM/'DenseTNT-CL1330-T1-a01-joinx-r2'
HOST='10.4.42.241'
ORDER='57a606496ed0b7d2bcd51d81115d33db7ee72095dd076deb234a88a62bb00a5c'
FP='2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489'
BIND241='2f2a49224b4414c6cc1fd9097ed8426dde2299515ee7c95ca07256b35cfb31e3'
CONFIG='ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226'
RECEIPT='e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631'
CODE='a143fe758adcab42e20f2574999fc4c3e31d49136ed17f60b20737c1bac78b23'
CHECK='c4f87bbfccd20165e5850c095376c7d5a8e9a5e512fb5750c2250448b3e0edd6'
ADD='3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'
ACL='25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
EXIT_LOG='8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e'
SSH_LOG='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
FLAGS=frozenset(('owner_order','synthetic_walk','exits_zero','all_closed','points_authenticated',
                 'unused','no_inflight','no_gpu','code_precheck'))
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")


def require(b):
    if not b:
        raise RuntimeError('HOLD')


def checked(path,pin):
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==pin)
    return raw


def load(path,key,digest):
    require(key not in sys.modules)
    src=checked(path,digest)
    spec=importlib.util.spec_from_file_location(key,path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[key]=module
    exec(compile(src,str(path),'exec'),module.__dict__)
    return module


def configuration(f):
    # As receive_stat.py: the configuration pin is read from the original bind241.json bytes.
    b=checked(BIND,BIND241)
    v=f.parse(b,'configuration')
    require(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()==b)
    require(v['configuration']==CONFIG and v['reader']==f.READER)
    return CONFIG


def render(f,source,raw,fp,cfg,receipt,add):
    require(f.sha(source)==CODE and f.sha(add)==ADD==f.ADD_SHA)
    f.points(raw,fp)
    f.pin(cfg,'config')
    f.pin(receipt,'receipt')
    bind=f.sha(f.canon([f.ID,ORDER,receipt,f.READER,cfg,fp,CODE,CHECK,ADD]))
    head=(b"set -eu\numask 077\nulimit -c 0\n"
          b"export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1\n"
          b"nice -n 19 "+f.PY.encode('ascii')+b" -IB - <<'PY'\n")
    script=(head+source+b"\nraise SystemExit(run("+repr(raw).encode('ascii')+b","+
            repr(fp).encode('ascii')+b","+repr(cfg).encode('ascii')+b","+
            repr(bind).encode('ascii')+b","+repr(add.hex()).encode('ascii')+b"))\nPY\n")
    text=script.decode('ascii')
    require(not DENY.search(text) and not RM.search(text))
    return script,bind


def verify(f,validator,so,bind):
    require(so.startswith(b'JOIN ') and so.endswith(b'\n') and len(so)<=262150)
    raw=so[5:-1]
    r=f.parse(raw,'response')
    require(f.canon(r)==raw and set(r)=={'extraction','attempt','binding','groups'} and
            r['extraction']==f.ID and r['attempt']==f.ATTEMPT and r['binding']==bind)
    require(validator.accepted(r['groups']) is True)
    return raw


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def put(acl,path,data):
    with path.open('xb') as fd:
        require(fd.write(data)==len(data))
        fd.flush()
        os.fsync(fd.fileno())
    acl.private(path,False)
    require(path.read_bytes()==data)


def custody(f,validator,acl,data,bind):
    # One fixed, private new directory is itself the non-reclaimable lock.
    acl.identity()
    acl.hold(LOG)
    acl.existing(LOG/'index.jsonl',False)
    require(not os.path.lexists(EVENT))
    acl.protect(EVENT,fresh=True)
    digest=f.sha(data)
    put(acl,EVENT/'request.sh',data)
    put(acl,EVENT/'sent',digest.encode('ascii'))
    n=len([p for p in LOG.iterdir() if p.is_dir()])+1
    d=LOG/('%04d_%s'%(n,HOST))
    acl.protect(d,fresh=True)
    put(acl,d/'request.txt',data)
    for folder in (EVENT,d):
        acl.private(folder,True)
    cmd=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
         '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@'+HOST,'bash --noprofile --norc -s']
    meta=dict(n=n,host=HOST,start=now(),request_sha256=digest)
    try:
        p=subprocess.run(cmd,input=data,capture_output=True,timeout=160)
        rc,so,se=p.returncode,p.stdout,p.stderr
    except subprocess.TimeoutExpired as e:
        rc,so,se='timeout',e.stdout or b'',e.stderr or b''
    except OSError:
        rc,so,se='unknown',b'',b''
    meta.update(end=now(),rc=rc,stdout_sha256=f.sha(so),stderr_sha256=f.sha(se))
    put(acl,d/'stdout.txt',so)
    put(acl,d/'stderr.txt',se)
    put(acl,d/'meta.json',json.dumps(meta,indent=1).encode())
    with (LOG/'index.jsonl').open('a',encoding='utf8') as log:
        log.write(json.dumps(meta)+'\n')
        log.flush()
        os.fsync(log.fileno())
    if rc==1 and not se and so.startswith(b'HOLD '):
        field=so[5:-1].decode('ascii')
        require(so.endswith(b'\n') and field in f.holds())
        return dict(meta,hold=field)
    require(rc==0 and not se)
    raw=verify(f,validator,so,bind)
    put(acl,EVENT/'joinx.json',raw)
    for folder in (EVENT,d):
        acl.private(folder,True)
    return dict(meta,accepted=f.sha(raw),bytes=len(raw),binding=bind)


def prepare():
    """Load and check everything; render the request in RAM. Returns (f, validator, acl, data, bind)."""
    require(Path.cwd()==T==Path(r'D:\Codex\2026-10-23\task-5') and
            HERE==T/'cl1329_keyan11/dense_t1_sum/join_supp' and sys.flags.isolated and sys.dont_write_bytecode
            and __debug__)
    checked(DSUM/'ORDER_OWNER_DENSE_T1_JOIN_20261222.md',ORDER)
    checked(ORIG/'exit_log.py',EXIT_LOG)
    checked(LOG.parent/'ssh_log.py',SSH_LOG)
    acl=load(ORIG/'owner_only.py','joinx_acl',ACL)
    acl.identity()
    f=load(HERE/'joinx_r2.py','joinx',CODE)
    validator=load(HERE/'validate_join_r2.py','joinx_validate',CHECK)
    cfg=configuration(f)
    raw=checked(MAIN/'records/DENSE_FOUR_POINTS24_01.json',FP)
    add=checked(ADDENDUM,ADD)
    data,bind=render(f,checked(HERE/'joinx_r2.py',CODE),raw,FP,cfg,RECEIPT,add)
    return f,validator,acl,data,bind


def offline():
    """Render in RAM only. Administrative digests only; writes nothing."""
    try:
        f,_,_,data,bind=prepare()
        require(not os.path.lexists(EVENT))
        return dict(request_sha256=f.sha(data),bytes=len(data),binding=bind)
    except Exception:
        return {'hold':'offline'}


def receive_once(*,request_sha256,preconditions):
    """Caller supplies the request digest of its own offline render and the truthfully checked preconditions."""
    try:
        require(type(preconditions) is dict and set(preconditions)==FLAGS and
                all(v is True for v in preconditions.values()))
        f,validator,acl,data,bind=prepare()
        require(f.sha(data)==request_sha256)
        require(not os.path.lexists(EVENT))
        return custody(f,validator,acl,data,bind)
    except Exception:
        return {'hold':'custody'}
