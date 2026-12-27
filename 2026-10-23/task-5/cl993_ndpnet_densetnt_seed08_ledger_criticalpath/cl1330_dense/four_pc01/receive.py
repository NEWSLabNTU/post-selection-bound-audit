"""PC custody candidate. Import is inert. No CLI, no test/live switch.
The original custodian calls receive_once only on a confirmed exclusive handoff.
"""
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
T=HERE.parents[2]
MAIN=T/'cl_mainline_operations_20261222'
ORIG=T/'cl1330_keyan10/t1/exit_custody'
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log'
EVENT=HERE.parent/'DenseTNT-CL1330-T1-a01-four-r3'
HOST='10.4.42.241'
OWNER='e320ed4e43f6fc10ede7f69e02de2b2dde1fa22fbe1237c008a443f0c8e295e1'
SCOPE='56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b'
FP='2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489'
COMPLETE='c2c3dfe78cbbbcfd688b4176fb0223dd54d1d9b726b8d737ba67823d12533fd4'
J='8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8'
REFERENCE='483a4ea880a9685177ffeb9f6c6f8eb408796fd45d5c2eb7d5f9a86ed2e21bb8'
CLAIMS='bc8c8f5f097d546ece2c2b070cef158bfadc4817842749b339731e75efcf57b0'
CODE='024a49efdc6b4673e15ff848066dfedeebc652692f4727950be290efdeec751a'
CHECK='0924d4a62fc238eec2370ce8f3c1629734eafbbffcd1467af5f0e8b040a6b15f'
ACL='25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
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


def render(f,source,raw,fp,cfg,receipt):
    require(f.sha(source)==CODE)
    f.points(raw,fp)
    f.pin(cfg,'config')
    f.pin(receipt,'receipt')
    bind=f.sha(f.canon([f.ID,OWNER,SCOPE,REFERENCE,CLAIMS,J,COMPLETE,receipt,f.READER,cfg,fp,CODE,CHECK]))
    script=(b"set -eu\numask 077\nulimit -c 0\n/usr/bin/python3 -IB - <<'PY'\n"+source+
            b"\nraise SystemExit(run("+repr(raw).encode('ascii')+b","+
            repr(fp).encode('ascii')+b","+repr(cfg).encode('ascii')+b","+
            repr(bind).encode('ascii')+b"))\nPY\n")
    text=script.decode('ascii')
    require(not DENY.search(text) and not RM.search(text))
    return script,bind


def verify(f,validator,so,bind):
    require(so.startswith(b'FOUR ') and so.endswith(b'\n') and len(so)<=262150)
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
        static={'schema','host','file','directory','path','size','identity','passing','receipts',
                'joint','restricted_summary','points24','config','count','band','m_mm','T',
                'extension.passing','missing_pairs','pair.identity',*f.PL,*f.HE,*f.ARMS.values(),
                *f.BOTH,*f.CLASSES,*f.PARTS,*f.DIRECT}
        static.update('closed-'+s for s in f.SEEDS)
        static.update(s+'.'+k for s in f.GROUPS for k in
                      (*f.FIELDS,*f.ARMS,'seed_sha256','seed','identity','F0-29'))
        require(so.endswith(b'\n') and field in static)
        return {'hold':field}
    require(rc==0 and not se)
    raw=verify(f,validator,so,bind)
    put(acl,EVENT/'four.json',raw)
    for folder in (EVENT,d):
        acl.private(folder,True)
    return dict(meta,accepted=f.sha(raw),binding=bind)


def receive_once(*,config,receipt,preconditions):
    """Caller supplies independently confirmed historical config/receipt and handoff.
    Never supply mutable file paths, arbitrary commands or a second attempt.
    """
    try:
        require(Path.cwd()==T==Path(r'D:\Codex\2026-10-23\task-5') and
                HERE==T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/four_pc01' and
                sys.flags.isolated and sys.dont_write_bytecode and __debug__)
        require(set(preconditions)=={'original_custodian','exclusive241','unused','no_inflight',
                'no_revocation','exits_zero','all_closed','primary8','supplement33','points_authenticated',
                'current_dispatch'} and all(x is True for x in preconditions.values()))
        checked(MAIN/'OWNER_DENSE_FOUR_20261222.json',OWNER)
        checked(MAIN/'DENSE_SUPPLEMENT_SCOPE_20261222_r3.md',SCOPE)
        checked(MAIN/'DENSE_FOUR_AUTH_REFERENCE_20261222_r4.md',REFERENCE)
        checked(MAIN/'CLAIMS_DENSE_FOUR_AUTH_REFERENCE_20261222_r4.txt',CLAIMS)
        checked(ORIG/'exit_log.py','8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e')
        checked(LOG.parent/'ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
        acl=load(ORIG/'owner_only.py','four_acl',ACL)
        acl.identity()
        require(not os.path.lexists(EVENT))
        f=load(HERE/'four.py','four',CODE)
        validator=load(HERE/'validate.py','four_validate',CHECK)
        require(receipt.startswith('e88774da') and receipt!=config)
        raw=checked(MAIN/'records/DENSE_FOUR_POINTS24_01.json',FP)
        data,bind=render(f,checked(HERE/'four.py',CODE),raw,FP,config,receipt)
        return custody(f,validator,acl,data,bind)
    except Exception:
        return {'hold':'custody'}
