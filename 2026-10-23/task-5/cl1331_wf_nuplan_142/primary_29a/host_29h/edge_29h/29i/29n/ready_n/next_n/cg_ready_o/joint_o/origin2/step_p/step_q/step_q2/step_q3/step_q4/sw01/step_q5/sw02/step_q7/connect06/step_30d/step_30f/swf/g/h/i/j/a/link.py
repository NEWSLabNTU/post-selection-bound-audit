"""Offline source join. This module has no activation, I/O or admission path.
Only the original reviewer provides client bytes and their independent pins.
The worker includes no runtime arguments, claim, business data or credentials.
"""
import ast
from hashlib import sha256
from types import ModuleType

MANAGER = '9868201a2e12fc571a731b1e699fc13aaed56b8b9f0ee567c84fc20e94297960'
ATTACH = 'fc638c1ab20309833d61969c351a1fdd223dbd7713466c6e61dfc45cc1130cff'
EDGE = '4dcfc73761cc3118466b4ed240dd5b8ac307849e59dcd7b050a3b5115719bf24'


def need(ok):
    if not ok:
        raise ValueError('unbound 30J source')


def pin(raw, expected):
    need(type(raw) is bytes and raw and type(expected) is str and
         sha256(raw).hexdigest() == expected)
    return raw


def source(item, method):
    # Ordinary, externally reviewed local code. Not a network loader.
    need(type(item) is tuple and len(item) == 2)
    raw = pin(*item)
    unit = ast.parse(raw)
    node, = (f for f in unit.body if isinstance(f, ast.FunctionDef) and f.name == method)
    need(len(node.args.posonlyargs + node.args.args) == 3 and
         all(x is not None for x in node.args.kw_defaults))
    compile(raw, method+'.py', 'exec', dont_inherit=True)
    return item


def _events(item):
    # Existing PORT callbacks may be supplied verbatim. Otherwise use the
    # controller's already reviewed event opener directly. No second channel.
    need(type(item) is tuple and len(item) == 2)
    raw = pin(*item)
    unit = ast.parse(raw)
    names = [f.name for f in unit.body if isinstance(f, ast.FunctionDef)]
    if 'open_events' in names:
        return source(item, 'open_events')
    need(all(names.count(k) == 1 for k in ('attest_loaded', 'attest_origins', 'child_inputs')))
    wrapper = (b'def open_events(pid, ppid, seed):\n'
               b'    import hashlib, types\n'
               b'    raw = '+repr(raw).encode('ascii')+b'\n'
               b'    if hashlib.sha256(raw).hexdigest() != '+repr(item[1]).encode('ascii')+b':\n'
               b'        raise RuntimeError("unverified client")\n'
               b'    c = types.ModuleType("p09_original_events")\n'
               b'    exec(compile(raw, "original_events.py", "exec", dont_inherit=True), vars(c))\n'
               b'    return dict(attest_loaded=c.attest_loaded, attest_origins=c.attest_origins, inputs=c.child_inputs)\n')
    compile(raw, 'original_events.py', 'exec', dont_inherit=True)
    # This digest is only an inner consistency check. Review the whole worker independently.
    return source((wrapper, sha256(wrapper).hexdigest()), 'open_events')


def _join(edge, attachment, policy, events):
    pin(edge, EDGE)
    pin(attachment, ATTACH)
    # The linker replaces no prior program. Manager executes this single definition
    # in a fresh dictionary. Local bytes are constants, not spawn arguments.
    return (b'def child_surface(pid, ppid, seed):\n'
            b'    from hashlib import sha256\n'
            b'    from types import ModuleType\n'
            b'    boot = '+repr(policy).encode('ascii')+b'\n'
            b'    client = '+repr(events).encode('ascii')+b'\n'
            b'    raw = '+repr(edge).encode('ascii')+b'\n'
            b'    if sha256(raw).hexdigest() != '+repr(EDGE).encode('ascii')+b':\n'
            b'        raise RuntimeError("host code identity")\n'
            b'    host = ModuleType("p09_child_host")\n'
            b'    exec(compile(raw,"edge.py","exec",dont_inherit=True),vars(host))\n'
            b'    return host.enter(pid, ppid, seed, boot, client, '
            +repr(attachment).encode('ascii')+b')\n')


def render(manager, *, worker, worker_sha):
    pin(manager, MANAGER)
    m = ModuleType('cl812_manager30i')
    exec(compile(manager, 'manager30i.py', 'exec', dont_inherit=True), vars(m))
    return m.render(worker=worker, worker_sha=worker_sha)


def prepare(*, edge, attachment, policy, events):
    """Make candidate worker bytes. Both source pairs must already be reviewed.
    Review the full return independently before using render. No self-approval.
    """
    worker = _join(edge, attachment, source(policy, 'packet'), _events(events))
    compile(worker, 'worker_origin.py', 'exec', dont_inherit=True)
    return worker
