"""Run only in the independent, already admitted manager, before any work.
The application owner supplies the immutable file and a separately approved
worker event adapter. Never load a path or code supplied by a worker.
"""
import ast
import hashlib
import os
from pathlib import Path
import runpy
import stat
import sys
from threading import Lock

_USED = Lock()
_EXE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
_BODY = '3531a97259f83efbadff0b11aae2a46686d912c0d0086b789ce8a6b77c04038c'


def require(ok):
    if not ok:
        raise ValueError('CL812 admission')


def pin(raw, approved):
    require(type(raw) is bytes and raw and type(approved) is str and
            hashlib.sha256(raw).hexdigest() == approved)


def render(*, worker, worker_sha):
    """Only approved ordinary worker client source. No ticket, plan or runtime secret."""
    pin(worker, worker_sha)
    pin(BODY, _BODY)
    node, = ast.parse(worker).body
    require(type(node) is ast.FunctionDef and node.name == 'child_surface'
            and not node.decorator_list and not node.args.defaults
            and not node.args.kwonlyargs and not node.args.posonlyargs
            and not node.args.kwarg and not node.args.vararg and node.returns is None
            and len(node.args.args) == 3 and not any(a.annotation for a in node.args.args))
    compile(worker, 'worker_origin.py', 'exec', dont_inherit=True)
    main = b''.join(k.encode('ascii') + b' = ' + repr(raw).encode('ascii') + b'\n'
                    for k, raw in [('BLOCK', BLOCK), ('ROUTE', ROUTE), ('RECEIPT', RECEIPT),
                                   ('WORKER', worker)]) + BODY
    compile(main, 'cg06_main.py', 'exec', dont_inherit=True)
    return main


def _stable(path, approved_id, expected):
    require(type(path) is str and path.endswith('.py') and Path(path).is_absolute()
            and str(Path(path).resolve(strict=True)) == path and
            type(approved_id) is tuple and len(approved_id) == 2 and
            all(type(i) is int and i > 0 for i in approved_id))
    def identity(st):
        require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and
                not st.st_mode & 0o022 and st.st_size == len(expected)
                and (st.st_dev, st.st_ino) == approved_id)
        return st.st_uid, st.st_mode, st.st_mtime_ns, st.st_ctime_ns
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW |
                           os.O_NONBLOCK), 'rb') as f:
        before = identity(os.fstat(f.fileno()))
        require(f.read(len(expected)+1) == expected)
        require(before == identity(os.fstat(f.fileno())) == identity(os.lstat(path)))
        return before


def dispatch(*, path, identity, main_sha, worker, worker_sha, material, open_events):
    """Once, in the real protected manager. No CLI, login, permissions or subprocess here.
    The independent outer custodian guarantees immutable ancestry and file contents
    across run_path and spawn. Its external loss monitor must cover this whole call.
    """
    try:
        require(_USED.acquire(False) and sys.platform == 'linux' and sys.executable == _EXE
                and sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site
                and sys.flags.utf8_mode and not sys.flags.optimize and len(sys.argv) == 1
                and not {'numpy','h5py','cl812_limits30h','cl812_host30h_l'}.intersection(sys.modules))
        main = render(worker=worker, worker_sha=worker_sha)
        pin(main, main_sha)
        stamp = _stable(path, identity, main)
        result = runpy.run_path(path, run_name='__main__',
                                init_globals={'_cl812_parent': (material, open_events)})
        require(result['_cl812_result'] == dict(seed=20261006, status='ACCOUNTED'))
        require(stamp == _stable(path, identity, main))
        return result['_cl812_result']
    except BaseException:
        raise SystemExit(1) from None
