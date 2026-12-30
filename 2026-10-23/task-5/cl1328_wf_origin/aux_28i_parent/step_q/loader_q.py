"""Original custodian only. No command-line or service entry.

The independently approved host loads *these* measured bytes with __file__
and __a23_q_origin__ already bound. No caller-supplied approval or handle.
Origin = (coordinator, entrusted, (actual_loader, actual_runtime, handle),
          (parent28i, direct, supervisor, parent41, support, handles)).
All six program values are bytes. The authenticated host keeps the ancestor
live across the call and remains responsible after handle closure.
"""
from hashlib import sha256
import threading

_PINS = (
    'f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3',
    '2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273',
    '990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703',
    '57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070',
    'affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c',
    '83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a',
)
_INSTANCE = 'WF241_EXISTING_AM28_C'
_LOCK = threading.Lock()
_ORIGIN = globals().pop('__a23_q_origin__', None)


def _require(ok):
    if not ok:
        raise PermissionError('HOLD')


def _bind(origin):
    _require(type(origin) is tuple and len(origin) == 4)
    public, local, measured, programs = origin
    _require(all(type(t) is tuple for t in origin))
    _require(len(public) == len(local) == 8 and len(measured) == 3)
    _require(len(programs) == len(_PINS) and all(type(b) is bytes for b in programs))
    observed = tuple(sha256(b).hexdigest() for b in programs)
    _require(observed == _PINS)
    real_loader, real_runtime, ancestor = measured
    _require(type(ancestor) is int and ancestor > 0)
    # Loader and runtime attestation are provided by the original host, not
    # derived from local variables, environment, custody or the offered body.
    _require(all(type(p) is str and len(p) == 64 for p in
                 (real_loader, real_runtime, public[5],public[6],public[7])))
    actual = (observed[0], real_loader, real_runtime)
    _require(public[5:] == actual)
    _require(public[1] == _INSTANCE and type(public[2]) is int and public[2] == 1)
    _require((public[0],public[3]) == local[1:3])
    context = (public, local, actual + (ancestor,))
    return context, programs


def _load(origin):
    context, programs = _bind(origin)
    table = dict(__name__='a23_parent28i_bound', __file__=__file__,
                 __a23_verified_context__=context)
    exec(compile(programs[0], '<measured parent28i>', 'exec', dont_inherit=True), table)
    _require(table['_LOAD'] is context)
    _require(tuple(table[name] for name in
             ('_DIRECT','_SUPERVISOR','_PARENT','_SUPPORT','_HANDLES')) == _PINS[1:])
    return table['receive'], programs[1:]


def receive(*, decision, custody, submission, original_order, active_script,
            reader, request, image):
    """One original call. The original parent alone validates and spends."""
    global _ORIGIN
    try:
        with _LOCK:
            origin, _ORIGIN = _ORIGIN, None
        accept, sources = _load(origin)
        direct, supervisor, parent, support, handles = sources
        return accept(decision=decision, custody=custody, submission=submission,
                      direct=direct, original_order=original_order, active_script=active_script,
                      supervisor=supervisor, parent=parent, support=support, handles=handles,
                      reader=reader, request=request, image=image)
    except BaseException:
        return 'HOLD', None, None
