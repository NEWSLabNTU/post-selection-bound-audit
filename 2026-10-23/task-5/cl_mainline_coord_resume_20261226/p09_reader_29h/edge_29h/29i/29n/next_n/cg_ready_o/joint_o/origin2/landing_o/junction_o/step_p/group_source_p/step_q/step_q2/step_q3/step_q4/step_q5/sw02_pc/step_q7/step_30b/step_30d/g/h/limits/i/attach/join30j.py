"""Pure byte composition inside CL812. Never enter the worker or consume any event."""
from hashlib import sha256
from types import ModuleType
import ast

ATTACH = 'fc638c1ab20309833d61969c351a1fdd223dbd7713466c6e61dfc45cc1130cff'
MANAGER = '9868201a2e12fc571a731b1e699fc13aaed56b8b9f0ee567c84fc20e94297960'

def need(ok):
    if not ok:
        raise ValueError('unapproved assembly')


def pinned(raw, digest):
    need(type(raw) is bytes and raw and type(digest) is str and sha256(raw).hexdigest() == digest)


def bind(*, manager, attachment, host_worker, approved_host_sha):
    """Accept a single externally reviewed original, with no embedded supervision."""
    pinned(manager, MANAGER)
    pinned(attachment, ATTACH)
    pinned(host_worker, approved_host_sha)
    node, = ast.parse(host_worker).body
    need(type(node) is ast.FunctionDef and node.name == 'child_surface' and
         not node.decorator_list and node.returns is None and not node.args.kwonlyargs and
         not node.args.defaults and not node.args.vararg and not node.args.kwarg and
         not node.args.posonlyargs and len(node.args.args) == 3 and
         not any(a.annotation for a in node.args.args))
    compile(host_worker, 'original_worker.py', 'exec', dont_inherit=True)
    compile(attachment, 'attach30j.py', 'exec', dont_inherit=True)
    worker = ('def child_surface(pid, ppid, seed):\n    host_bytes = ' + repr(host_worker) +
              '\n    client_bytes = ' + repr(attachment) + '\n' + TAIL).encode('ascii')
    module = ModuleType('cl812_manager30i')
    exec(compile(manager, 'manager30i.py', 'exec', dont_inherit=True), vars(module))
    main = module.render(worker=worker, worker_sha=sha256(worker).hexdigest())
    # Return only candidate bytes. No self-approval for dispatch.
    return worker, main


TAIL = """    import sys
    from types import ModuleType
    host = ModuleType('cl812_original_worker')
    exec(compile(host_bytes, 'original_worker.py', 'exec', dont_inherit=True), vars(host))
    material, original = host.child_surface(pid, ppid, seed)
    def delayed(p, parent, member):
        if ((p, parent, member) != (pid, ppid, seed) or
                sys.modules['cl812_limits30h']._STATE[:2] != (pid, 'child')):
            raise SystemExit(1)
        module = ModuleType('cl812_attach30j')
        exec(compile(client_bytes, 'attach30j.py', 'exec', dont_inherit=True), vars(module))
        upstream = original(p, parent, member)
        if type(upstream) is not dict or set(upstream) != {'attest_loaded','attest_origins','inputs'}:
            raise SystemExit(1)
        return module.child_events(p, parent, member, loaded=upstream['attest_loaded'],
            origins=upstream['attest_origins'], collect=upstream['inputs'])
    return material, delayed
"""
