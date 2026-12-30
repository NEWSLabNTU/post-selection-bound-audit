nvidia-smi --help >/dev/null 2>&1 || exit 70
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 - <<'P09_PARENT_29N2'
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

try:
    result = observe()
except Exception:
    print('{"state":"HOLD"}')
    raise SystemExit(1)
sys.stdout.buffer.write(result)
P09_PARENT_29N2
