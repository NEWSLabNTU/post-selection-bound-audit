nvidia-smi --help >/dev/null || exit 68
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=''
exec /usr/bin/python3 -IB - <<'PY'
"""Pure code for a single original 241 custodian request. No import-time reads.
No production paths, account, expected IDs or receipt bytes in this copy.
"""
import hashlib
import json
import os
import pwd
import re
import socket
import stat

SEEDS = (20261006, 20261007, 20261008)
LIMIT = 2048
TAG = 'B3-intake'
STEP = 'ack-sent'
PREFIX = 'DenseTNT-CL1312-' + TAG
ORDER = 'DenseTNT-CL1330-T1-a01|WOMD|ACK28|'

def check(ok):
    if not ok:
        raise ValueError('identity')

def wire(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode('utf8')

def digest(b):
    return hashlib.sha256(b).hexdigest()

def pin(x):
    check(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and int(x,16)>0)
    return x

def tag(seed, plan, ack, intake):
    return digest((ORDER+str(seed)+'|'+pin(plan)+'|'+pin(ack)+'|'+pin(intake)).encode('ascii'))

def verify(raw, seed, expected):
    check(type(raw) is bytes and 0<len(raw)<=LIMIT)
    rec=json.loads(raw.decode('utf8'))
    # Exact original wire excludes duplicates, BOM, trailing bytes and nonfinite values.
    check(type(rec) is dict and raw==wire(rec))
    check(set(rec)=={'stage','step','seed','time_ns','plan','hash','body'})
    check(rec['stage']==TAG and rec['step']==STEP)
    check(type(rec['seed']) is int and rec['seed']==seed)
    check(type(rec['time_ns']) is int and rec['time_ns']>0)
    body=rec['body']
    check(type(body) is dict and set(body)=={'seed','payload','footer','manifest','index','intake'})
    check(type(body['seed']) is int and body['seed']==seed)
    for name in ('payload','footer','manifest','index','intake'):
        pin(body[name])
    check(digest(wire(body))==pin(rec['hash']))
    check(tag(seed,rec['plan'],rec['hash'],body['intake'])==pin(expected))

def sid(s):
    return (s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def folder(fd, uid):
    a=os.fstat(fd)
    check(stat.S_ISDIR(a.st_mode) and stat.S_IMODE(a.st_mode)==0o700 and a.st_uid==uid)
    return a

def take(fd,seed,uid):
    check(seed in SEEDS)
    name=str(seed)+'-'+STEP
    def registered():
        return os.stat(name,dir_fd=fd,follow_symlinks=False)
    a=registered()
    check(stat.S_ISREG(a.st_mode) and a.st_uid==uid and a.st_nlink==1)
    check(stat.S_IMODE(a.st_mode)==0o600 and 0<a.st_size<=LIMIT)
    f=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
    try:
        check(sid(os.fstat(f))==sid(a))
        b=os.read(f,a.st_size+1)
        check(len(b)==a.st_size and sid(a)==sid(os.fstat(f))==sid(registered()))
        return b
    finally:
        os.close(f)

def run(host,user,uid,root,expected):
    status={str(s):'NOT_CHECKED' for s in SEEDS}
    current=None
    opened=[]
    rc=70
    try:
        check(socket.gethostname()==host and os.getuid()==os.geteuid()==uid)
        check(pwd.getpwuid(uid).pw_name==user)
        check(tuple(sorted(expected))==tuple(map(str,SEEDS)) and len(set(expected.values()))==3)
        for h in expected.values():
            pin(h)
        parts=root.split('/')
        check(parts[0]=='' and len(parts)>2 and all(p not in ('','.','..') for p in parts[1:]))
        flags=os.O_DIRECTORY|os.O_NOFOLLOW|os.O_PATH
        opened.append(os.open('/',flags))
        for name in parts[1:]:
            opened.append(os.open(name,flags,dir_fd=opened[-1]))
        base=opened[-1]
        folder(base,uid)
        opened.append(os.open(PREFIX,flags,dir_fd=base))
        fd=opened[-1]
        start=folder(fd,uid)
        for s in SEEDS:
            current=str(s)
            verify(take(fd,s,uid),s,expected[current])
            status[current]='HISTORICAL_ACK_MATCH'
        check(sid(start)==sid(folder(fd,uid))==sid(os.stat(PREFIX,dir_fd=base,follow_symlinks=False)))
        for i,part in enumerate(parts[1:]):
            seen=os.stat(part,dir_fd=opened[i],follow_symlinks=False)
            check((seen.st_dev,seen.st_ino)==sid(os.fstat(opened[i+1]))[:2])
        rc=0
    except Exception as err:
        if current and status[current]=='NOT_CHECKED':
            status[current]='MISSING' if isinstance(err,FileNotFoundError) else 'NOT_VERIFIED'
        else:
            status={k:'NOT_VERIFIED' for k in status}
    finally:
        for fd in reversed(opened):
            try:
                os.close(fd)
            except Exception:
                rc=70
                status={k:'NOT_VERIFIED' for k in status}
    print(wire(status).decode('ascii'))
    return rc

raise SystemExit(run(*('newslab-server-241', 'thsxw', 1000090, '/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB', {'20261006': 'c1a4c7518300abf2e03c0e64db7ae5077ad163891f422b72eccf97d9dd0631a3', '20261007': '39dcb8859c93d31ac7940546fc8f839c02caa75d07d35defd4d6bd6926be1149', '20261008': 'abf58cd0824f5cd6ac4a725b1e1b9048d4c1bb8ca91d3e4d369ec0045c018bf1'})))
PY
