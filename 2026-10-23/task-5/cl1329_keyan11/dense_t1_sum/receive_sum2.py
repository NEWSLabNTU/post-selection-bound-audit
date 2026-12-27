"""PC custody for the owner's summary export of 2026-12-22 (research 11). Import is inert; no command line.
Derived from cl1330_dense/four_pc01/receive.py (32154fe8) and four_pc01_r2/gate.py (270c3265): same request frame,
ssh command, 160 s limit, owner-only ACL (owner_only.py 25a74dce), exclusive event folder as a one-time lock,
numbered ssh_log record and response checks. Changed: the extraction module (sumx.py), its validator, the
authorization record (the owner's order text) and the preconditions. The event folder lives in this folder.
Version 2 of receive_sum.py: loads sumx2.py and validate_sum2.py (row-name fix); nothing else changed."""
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
T=HERE.parents[1]
ORIG=T/'cl1330_keyan10/t1/exit_custody'
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log'
MAIN=T/'cl_mainline_operations_20261222'
BIND=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/event30/bind241.json'
EVENT=HERE/'DenseTNT-CL1330-T1-a01-sumx-r1'
HOST='10.4.42.241'
ORDER='380f5b6f84e5b4886ea01fe80a52be17ef53c47c573f56801cf138b7fd0ad12e'
FP='2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489'
BIND241='2f2a49224b4414c6cc1fd9097ed8426dde2299515ee7c95ca07256b35cfb31e3'
CONFIG='ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226'
RECEIPT='e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631'
CODE='850566214bef066563ac633e4ca6b9b74cc87d4a2dd4516e885e2aec5d7c9731'
CHECK='bce1594538ff16450c22d74a1874e09fcb4071dd7dafbc76b8c556c4054e45d4'
ACL='25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
EXIT_LOG='8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e'
SSH_LOG='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
FLAGS=frozenset(('owner_order','synthetic_walk','exits_zero','all_closed','points_authenticated',
                 'unused','no_inflight','no_gpu'))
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
    # As four_pc01_r2/gate.py: the configuration pin is read from the original bind241.json bytes.
    b=checked(BIND,BIND241)
    v=f.parse(b,'configuration')
    require(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()==b)
    require(v['configuration']==CONFIG and v['reader']==f.READER)
    return CONFIG


def render(f,source,raw,fp,cfg,receipt):
    require(f.sha(source)==CODE)
    f.points(raw,fp)
    f.pin(cfg,'config')
    f.pin(receipt,'receipt')
    bind=f.sha(f.canon([f.ID,ORDER,receipt,f.READER,cfg,fp,CODE,CHECK]))
    script=(b"set -eu\numask 077\nulimit -c 0\n/usr/bin/python3 -IB - <<'PY'\n"+source+
            b"\nraise SystemExit(run("+repr(raw).encode('ascii')+b","+
            repr(fp).encode('ascii')+b","+repr(cfg).encode('ascii')+b","+
            repr(bind).encode('ascii')+b"))\nPY\n")
    text=script.decode('ascii')
    require(not DENY.search(text) and not RM.search(text))
    return script,bind


def verify(f,validator,so,bind):
    require(so.startswith(b'SUMX ') and so.endswith(b'\n') and len(so)<=262150)
    raw=so[5:-1]
    r=f.parse(raw,'response')
    require(f.canon(r)==raw and set(r)=={'extraction','attempt','binding','groups'} and
            r['extraction']==f.ID and r['attempt']==f.ATTEMPT and r['binding']==bind)
    require(validator.accepted(r['groups']) is True)
    return raw


def static_fields(f):
    s={'schema','host','file','directory','path','size','identity','passing','receipts','joint',
       'restricted_summary','points24','config','gates','delta_mm','projection','projection.status',
       'projection.site','projection.site.mean','projection.site.intervals','projection.seeds',
       'projection.site.sentence'}
    s.update('projection.site.mean.'+k for k in f.METRICS)
    s.update('projection.site.intervals.'+k for k in f.METRICS)
    for x in f.SEEDS:
        s.update({'gates.'+x,x+'.seed_sha256',x+'.seed',x+'.identity',x+'.summary',x+'.controls',
                  x+'.controls.K2',x+'.controls.K7','projection.seeds.'+x,'projection.support.'+x})
        s.update(x+'.summary.'+k for k in f.STATS+('top_5pct_H_share',))
        s.update(x+'.controls.first.'+k for k in f.POLICIES)
        s.update(x+'.controls.K2.'+k for k in f.K2)
        s.update(x+'.controls.K7.'+k for k in f.K7)
    for x in f.GROUPS:
        s.update(x+'.'+k for k in f.FIELDS+('F0-29',f.VIEW,'C_eval.'+f.VIEW))
        s.update(x+'.'+f.VIEW+'.'+k for k in f.ROWS)
    return s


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
        require(so.endswith(b'\n') and field in static_fields(f))
        return dict(meta,hold=field)
    require(rc==0 and not se)
    raw=verify(f,validator,so,bind)
    put(acl,EVENT/'sumx.json',raw)
    for folder in (EVENT,d):
        acl.private(folder,True)
    return dict(meta,accepted=f.sha(raw),bytes=len(raw),binding=bind)


def prepare():
    """Load and check everything; render the request in RAM. Returns (f, validator, acl, data, bind)."""
    require(Path.cwd()==T==Path(r'D:\Codex\2026-10-23\task-5') and
            HERE==T/'cl1329_keyan11/dense_t1_sum' and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    checked(HERE/'ORDER_OWNER_DENSE_T1_SUM_20261222.md',ORDER)
    checked(ORIG/'exit_log.py',EXIT_LOG)
    checked(LOG.parent/'ssh_log.py',SSH_LOG)
    acl=load(ORIG/'owner_only.py','sumx_acl',ACL)
    acl.identity()
    f=load(HERE/'sumx2.py','sumx2',CODE)
    validator=load(HERE/'validate_sum2.py','sumx_validate',CHECK)
    cfg=configuration(f)
    raw=checked(MAIN/'records/DENSE_FOUR_POINTS24_01.json',FP)
    data,bind=render(f,checked(HERE/'sumx2.py',CODE),raw,FP,cfg,RECEIPT)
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
