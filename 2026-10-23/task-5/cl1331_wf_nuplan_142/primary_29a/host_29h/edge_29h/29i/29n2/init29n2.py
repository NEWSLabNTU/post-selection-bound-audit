"""PC candidate for a separately approved, exclusive custodian. No CLI, credentials,
network, service or business entry. Never run this merely to check availability.
The private parent and target remain exclusively controlled until external receipt.
"""
from pathlib import Path, PurePosixPath
import re
import hashlib
import json
import os
import stat
import sys

PARENT = '/home/thsxw'
NAME = 'p09_host_29n_a01'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def require(ok, why):
    if not ok:
        raise RuntimeError(why)


def encoded(item):
    return (json.dumps(item,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')


def observe():
    require(sys.platform=='linux' and sys.executable==PY and sys.flags.isolated
            and sys.flags.no_site and sys.dont_write_bytecode, 'interpreter')
    p = os.lstat(PARENT)
    require(stat.S_ISDIR(p.st_mode) and os.path.realpath(PARENT)==PARENT
            and p.st_ino and p.st_uid==os.geteuid() and os.access(PARENT,os.W_OK|os.X_OK),
            'parent')
    try:
        os.lstat(os.path.join(PARENT,NAME))
    except FileNotFoundError:
        pass
    else:
        raise RuntimeError('occupied')
    def signature(s):
        require(stat.S_ISREG(s.st_mode) and s.st_ino, 'interpreter kind')
        return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns
    h = hashlib.sha256()
    ident = signature(os.stat(PY))
    with open(PY,'rb') as stream:
        require(signature(os.fstat(stream.fileno()))==ident, 'interpreter open')
        for part in iter(lambda:stream.read(65536),b''):
            h.update(part)
        require(signature(os.fstat(stream.fileno()))==ident, 'interpreter changed')
    require(signature(os.stat(PY))==ident, 'interpreter path')
    return encoded(dict(state='OBSERVED_ONLY',root=NAME,absent=True,
                        parent=[p.st_dev,p.st_ino],owned_wx=True,
                        executable=list(ident),version=list(sys.version_info[:3]),
                        sha256=h.hexdigest()))


PLAN = 'c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2'
STATION = '10.4.42.241'


def digest(raw):
    require(type(raw) is bytes, 'bytes')
    return hashlib.sha256(raw).hexdigest()


def _rows(plan):
    require(digest(plan)==PLAN,'plan identity')
    data = json.loads(plan)
    require(data['host']==STATION and data['directory']==NAME and
            data['format']=='P09_SOFTWARE_56_CANDIDATE','plan scope')
    rows = data['entries']
    require(len(rows)==len({r['key'] for r in rows})==56,'inventory count')
    for row in rows:
        for name in ('key','source'):
            text = row[name]
            p = PurePosixPath(text)
            require(re.fullmatch(r'[a-zA-Z0-9_.+/-]+',text) and not p.is_absolute()
                    and '..' not in p.parts and p.parts and str(p)==text,'relative name')
        require(row['relative']=='software/'+row['key'] and
                re.fullmatch('[a-f0-9]{64}',row['sha256']),'member identity')
    return rows


def _validated(rows, payloads):
    require(type(payloads) is dict,'payload collection')
    accepted = payloads.copy()
    require(len(rows)==56 and set(accepted)=={r['key'] for r in rows},'payload count')
    for r in rows:
        require(digest(accepted[r['key']])==r['sha256'],'software changed')
    return accepted


def collect_software(plan, read_approved):
    """For the original software custodian only. No path discovery or file fallback."""
    rows = _rows(plan)
    return _validated(rows,{r['key']:read_approved(r['source']) for r in rows})


def _sync(folder):
    if os.name=='posix':
        fd = os.open(folder,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def _identity(path, folder, private=True):
    st = path.lstat()
    require(path.is_absolute() and path.resolve(strict=True)==path and st.st_ino,
            'unresolved location')
    if folder:
        require(stat.S_ISDIR(st.st_mode),'directory kind')
    else:
        require(stat.S_ISREG(st.st_mode) and st.st_nlink==1,'file kind')
    if os.name=='posix':
        require(st.st_uid==os.geteuid(),'unexpected owner')
        if private:
            require(stat.S_IMODE(st.st_mode)==(0o700 if folder else 0o600),'private mode')
    return [str(path),st.st_dev,st.st_ino]


def _write_new(path, body):
    flags = os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0)
    fd = os.open(path,flags,0o600)
    with os.fdopen(fd,'wb') as f:
        require(f.write(body)==len(body),'short write')
        f.flush()
        os.fsync(f.fileno())
        st = os.fstat(f.fileno())
    _sync(path.parent)
    return [str(path),st.st_dev,st.st_ino]


def _readback(path, identity, expected):
    require(_identity(path,False)==identity,'file replacement')
    fd = os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0))
    with os.fdopen(fd,'rb') as f:
        st = os.fstat(f.fileno())
        require([str(path),st.st_dev,st.st_ino]==identity,'descriptor replacement')
        raw = f.read()
        end = os.fstat(f.fileno())
    require((end.st_size,end.st_mtime_ns)==(st.st_size,st.st_mtime_ns)
            and _identity(path,False)==identity and digest(raw)==expected,'software readback')


def _place(parent, parent_id, rows, payloads):
    """Caller controls the private namespace. Any failure leaves all evidence in place."""
    fixed = _validated(rows,payloads)
    root = parent/NAME
    dirs = {}
    def stable_dir(p):
        require(_identity(p,True,p!=parent)==dirs[p],'directory replacement')
    def new_dir(p):
        stable_dir(p.parent)
        p.mkdir(mode=0o700,parents=False,exist_ok=False)
        _sync(p.parent)
        dirs[p] = _identity(p,True)
    dirs[parent] = [str(parent),*parent_id]
    new_dir(root)
    for key in ('source','objects','admin','software'):
        new_dir(root/key)
    created = []
    for row in rows:
        path = root/row['relative']
        for prefix in reversed(path.parents):
            if prefix!=root and root in prefix.parents and prefix not in dirs:
                new_dir(prefix)
        stable_dir(path.parent)
        created.append((row,_write_new(path,fixed[row['key']])))
    lock = root/'admin'/'mutex'
    stable_dir(lock.parent)
    # C4968 needs a byte for locking. There is no owner, reservation or business token.
    lock_id = _write_new(lock,b'\0')
    for row, identity in created:
        _readback(Path(identity[0]),identity,row['sha256'])
    _readback(lock,lock_id,digest(b'\0'))
    for p in dirs:
        stable_dir(p)
    require(len({tuple(v[1:]) for v in list(dirs.values())+
                [v for r,v in created]+[lock_id]})==len(dirs)+57,'identity collision')
    anchors = dict(source=dirs[root/'source'], objects=dirs[root/'objects'], mutex=lock_id)
    locations = {row['key']:v[0] for row,v in created}
    layout = encoded(dict(host=STATION,roots=anchors,software=locations))
    evidence = dict(state='SOFTWARE_ONLY',root=dirs[root],store=dirs[root/'admin'],
                    software=dirs[root/'software'],roots=anchors,layout_sha256=digest(layout),
                    entries=[dict(key=r['key'],location=v,sha256=r['sha256']) for r,v in created])
    return layout,evidence


def _confirm(observed, approved_sha256, fresh):
    require(digest(observed)==approved_sha256,'unbound observation')
    require(fresh()==observed,'parent or interpreter drift')
    return json.loads(observed)['parent']


def install(plan, payloads, *, observed, approved_sha256):
    """After external approval only. Returns two private byte strings; grants no run."""
    rows = _rows(plan)
    fixed = _validated(rows,payloads)
    parent_id = _confirm(observed,approved_sha256,observe)
    layout,evidence = _place(Path(PARENT),parent_id,rows,fixed)
    evidence.update(observation_sha256=approved_sha256,plan_sha256=PLAN)
    return layout,encoded(evidence)
