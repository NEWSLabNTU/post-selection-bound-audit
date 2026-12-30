nvidia-smi --help >/dev/null || exit 71
set -eu
ulimit -c 0
exec /usr/bin/python3 -IB - <<'DENSE_29N_ADMIN_ONLY'
"""29N: frozen Dense B anchors, administration only. No research member open."""
import hashlib
import json
import os
from pathlib import Path
import stat

SEEDS = ('20261006', '20261007', '20261008')
DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
DT_ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
DT_CODE = DT_ROOT + '/code/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
R9_SHA = 'f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1'
PRIM_SHA = 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb'
B_ROOT = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'
CLOSE_PATH = '/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B4/0-B4-close'
CLOSE_FILE_SHA = 'c2804f067504e5df5472bc87fc8d2aeed1e9551038a8a0257b1e645f9643aae5'
CLOSE_IDENT = '833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
WEIGHTS = {'20261006': '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce',
           '20261007': '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156',
           '20261008': '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d'}
B1_ATTEMPT = {'20261006': 'DT-B1-CL1307-a01', '20261007': 'DT-B1-CL1322-07-a01', '20261008': 'DT-B1-CL1322-08-a01'}
N, ROWB, NWIN = 3299254, 2933, 5858
INDEX='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
ACT='36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a'
H=Path('/mnt/evo/thsxw/cl1137_reader_real_inputs')
NATIVE=H/'inputs/windows.jsonl'
CACHE=H/'inputs/indexes/cache/WINDOWS.jsonl'
FEATURES=H/'k31_a.jsonl'
CACHE_SHA='cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
FEATURES_SHA='74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'
T1_SOFTWARE = {
 "worker24.py": "758a3cc314b2ce863f9bab6e84d8f7dd8a7e917b71f30c137d8c802470700f40",
 "cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py": "76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968",
 "cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py": "f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1",
 "cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py": "dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb",
 "bridge/transfer.py": "c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4",
 "bridge/reader.py": "8f2c53e73df5139130c93025d1262664d3deb7ce97e4af0fe7d2b322f74a08c8",
 "activation24.py": "cb5299cfc96a87e2a5a12f68f5af2149219b5f2f45dfc67db0b8821e4ce5c23f",
 "pair24.py": "ca12965725c256798439ba0aaecb98a4b832e49d88901f3cab48586c5d5966be",
 "bridge/downstream.py": "deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5",
 "leg24.py": "cbf8725d681d89038c7ebcf92692ae5ff91e80e48de7f3885684777477374e6d"
}

SIZE = N*ROWB
CLOSE = Path(CLOSE_PATH)
SW = Path(DT_ROOT)/'code'
FIXED = { 'native': NATIVE, 'cache': CACHE, 'features': FEATURES }
SHARED = {'native': INDEX,'cache': CACHE_SHA,'features': FEATURES_SHA}
for _k in SEEDS:
    for _role,_ending in (('manifest','manifest.json'), ('index','windows.jsonl'), ('stream','first30.bin')):
        FIXED[_k+'.'+_role] = Path(B_ROOT)/('densetnt_'+_k+'_'+_ending)
ADMIN = {'close': CLOSE, **{'code.'+k:SW/k for k in T1_SOFTWARE}}
ALL = dict(ADMIN,**FIXED)
TAG = 'DenseTNT-CL1330-T1-a01'

def require(ok, name):
    if not ok:
        raise ValueError(name)

def sha(buf):
    return hashlib.sha256(buf).hexdigest()

def ident(v):
    return sha(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode('utf-8'))

def pairs(seq):
    v=dict(seq)
    require(len(v)==len(seq),'duplicate')
    return v

def strict(raw):
    return json.loads(raw.decode('utf-8'),object_pairs_hook=pairs,
                      parse_constant=lambda x: require(False,'constant'))

def pin(s):
    return type(s) is str and len(s)==64 and all(c in '0123456789abcdef' for c in s) and s!='0'*64

def close_record(raw):
    require(sha(raw)==CLOSE_FILE_SHA,'close-bytes')
    obj=strict(raw)
    require(ident(obj)==CLOSE_FILE_SHA and obj['stage']=='B4' and obj['step']=='B4-close'
            and type(obj['seed']) is int and obj['seed']==0, 'close-role')
    c=obj['body']
    require(ident(c)==CLOSE_IDENT==obj['hash'] and c['plan']==obj['plan']
            and all(pin(c[p]) for p in ('plan','basis')), 'close-body')
    for table in ('ledgers','intakes','anchors'):
        require(tuple(sorted(c[table]))==SEEDS, 'cohort')
    for k in SEEDS:
        e=c['ledgers'][k]
        require(e['file']==str(FIXED[k+'.stream']) and e['manifest']==FIXED[k+'.manifest'].name
                and e['checkpoint']==WEIGHTS[k], 'entry')
        require(all(pin(e[p]) for p in ('manifest_sha','payload','index_sha','footer_sha',
                                        'readback_sha','S0_F0_sha'))
                and pin(c['intakes'][k]) and pin(c['anchors'][k]), 'bindings')
        require(e['accepted']==ident(['DenseTNT',int(k),e['payload'],WEIGHTS[k],e['readback_sha']]),
                'readback')
    return c

def metadata(role):
    p=ALL[role]
    require(p.is_absolute() and p.resolve(strict=True)==p, 'fixed-location')
    s=p.lstat()
    require(stat.S_ISREG(s.st_mode) and s.st_size>0 and s.st_nlink==1,'regular-member')
    if role not in SHARED:
        require(s.st_uid==os.getuid() and stat.S_IMODE(s.st_mode)==0o600,'private')
    if role.endswith('.stream'):
        require(s.st_size==SIZE,'span')
    return state(s)

def state(s):
    return (s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def admin_bytes(role):
    p=ADMIN[role]
    before=metadata(role)
    require(before[5]<=2**20,'admin-bound')
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,'rb') as f:
        require(state(os.fstat(fd))==before,'admin-identity')
        raw=f.read(before[5]+1)
        require(len(raw)==before[5] and state(os.fstat(fd))==before==metadata(role),'admin-change')
    return raw

def status():
    import sys, socket, pwd
    require(__debug__ and sys.flags.isolated and sys.dont_write_bytecode
            and socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
            and pwd.getpwuid(os.getuid()).pw_name=='thsxw','site')
    for key,expected in T1_SOFTWARE.items():
        require(sha(admin_bytes('code.'+key))==expected, 'software')
    close_record(admin_bytes('close'))
    result={}
    for role in FIXED:
        try:
            metadata(role)
            result[role]=True
        except (ValueError,OSError,RuntimeError):
            result[role]=False
    return dict(job='P12-DenseTNT-29N',scope='admin-only',close=True,software=True,
                regular=result,provenance_verified=False,opened_members=0)

try:
    answer=status()
except Exception:
    print('P12-DenseTNT-29N ADMIN_HOLD')
    raise SystemExit(72) from None
print(json.dumps(answer,sort_keys=True,separators=(',',':')))
if not all(answer['regular'].values()):
    raise SystemExit(73)
DENSE_29N_ADMIN_ONLY
