"""A23. For the already authenticated original Windows parent, in that process only.

The host verifies this exact adapter before loading. At load time it supplies
__file__ and __a23_q4_host__ = (coordinator, entrusted, measured_runtime,
retained_ancestor, sources). The two independent immutable records have the
parent28i layouts. sources holds measured bytes in LOCK_Q23 order, loader last.
The host retains custody of its original handle throughout and afterwards.
There is no alternate acquisition, discovery, command line or new issuer.
"""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import PureWindowsPath
import sys
import threading

_SOURCES = (
    'f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3',   # parent28i.py
    '2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273',   # direct28_final.py
    '990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703',   # supervisor41_final.py
    '57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070',   # parent41_final.py
    'affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c',   # custody28.py
    '83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a',   # handles39.py
    'e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449',   # loader_q.py
)
_HOST = globals().pop('__a23_q4_host__', None)
_LOCK = threading.Lock()
_HOLD = ('HOLD', None, None)


def _need(ok):
    if not ok:
        raise PermissionError('HOLD')


def _check_bundle(sources):
    _need(type(sources) is tuple and len(sources)==7 and
          all(type(s) is bytes for s in sources))
    observed = tuple(sha256(s).hexdigest() for s in sources)
    _need(observed == _SOURCES)
    return observed


def _native(sources):
    # Verified PC41 symbols only. No supervisor action, path-based open or token query.
    _check_bundle(sources)
    ns = dict(__name__='a23_pc41_definitions', __file__=__file__)
    exec(compile(sources[2], '<original PC41>', 'exec', dont_inherit=True), ns)
    return ns['native'](sources[5])


def _match(nt, h, expected):
    _need(type(h) is int and 0 < h < (1 << (8*nt.C.sizeof(nt.H)))-1)
    _need(type(expected) is tuple and len(expected)==3 and
          all(type(i) is int and 0 <= i < 2**32 for i in expected) and any(expected[1:]))
    flags = nt.U()
    _need(nt.handle_info(h,nt.ref(flags)) and not flags.value & 1)
    i = nt.info(h)
    _need(i.attributes & 16 and not i.attributes & 1024)
    _need((i.volume,i.id_hi,i.id_lo)==expected)


@contextmanager
def _loan(nt, retained, expected):
    """No ownership transfer of the original. Caller never takes a path."""
    _match(nt, retained, expected)
    process = nt.proc()
    copy = nt.H()
    # DUPLICATE_SAME_ACCESS. No DUPLICATE_CLOSE_SOURCE and no inheritance.
    _need(nt.duplicate(process,retained,process,nt.ref(copy),0,0,2))
    try:
        _need(copy.value != retained)
        _match(nt,copy.value,expected)
        _match(nt,retained,expected)
        yield copy.value
    finally:
        try:
            _match(nt,copy.value,expected)
            _match(nt,retained,expected)
        finally:
            # Never close the host's original even if a platform anomaly is detected.
            _need(copy.value and copy.value != retained and nt.close(copy))
            _match(nt,retained,expected)


@contextmanager
def _linked(host):
    _need(sys.platform=='win32' and sys.flags.isolated and sys.dont_write_bytecode
          and sys.flags.utf8_mode and PureWindowsPath(sys.executable).is_absolute())
    _need(type(host) is tuple and len(host)==5)
    public, local, runtime, retained, sources = host
    pins = _check_bundle(sources)
    _need(type(public) is tuple and type(local) is tuple and len(public)==len(local)==8)
    _need(type(runtime) is str and len(runtime)==64 and public[5:]==(pins[0],pins[-1],runtime))
    _need((public[0],public[3])==local[1:3])
    nt = _native(sources)
    with _loan(nt,retained,local[4]) as h:
        origin = (public,local,(pins[-1],runtime,h),sources[:6])
        ns = dict(__name__='a23_loader_q_bound',__file__=__file__,
                  __a23_q_origin__=origin)
        try:
            exec(compile(sources[6], '<original loader_q>', 'exec', dont_inherit=True),ns)
            _need(ns['_ORIGIN'] is origin and ns['_PINS']==pins[:6])
            yield ns['receive']
        finally:
            # Also revoke an unclaimed loan if the host aborts before consuming.
            ns['_ORIGIN'] = None
            ns.pop('__a23_q_origin__',None)


def receive(*, decision, custody, submission, original_order, active_script,
            reader, request, image):
    """Only this entry is for the original host. Return after checked release only."""
    global _HOST
    try:
        with _LOCK:
            host, _HOST = _HOST, None
        with _linked(host) as original:
            result = original(decision=decision, custody=custody, submission=submission,
                              original_order=original_order, active_script=active_script,
                              reader=reader, request=request, image=image)
        return result
    except BaseException:
        return _HOLD
