"""CG(F0) development 06. Measured in-process adapter for the CL812 30H protocol.
Only the original authenticated file can provision its parent and fresh child.
The source and holding processes continue to use the separate route06 entries.
"""
from hashlib import sha256
import os
import sys
from threading import Lock
from types import ModuleType

SEED = 20261006
ROUTE = '3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1'
SUPERVISOR = '7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4'
_ENTER = Lock()
_TAKE = Lock()
_CHILD = None


def require(ok, where):
    if not ok:
        raise ValueError(where)


def digest(data):
    require(type(data) is bytes, 'immutable handoff')
    return sha256(data).hexdigest()


def module(raw, pin, name):
    require(digest(raw) == pin, 'software origin')
    unit = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def _activate(role, route, image, *, runtime, installation, peer_receipt, identities,
              approved, actual, index, files, independent, attest_loaded, attest_origins,
              process=None):
    # Keep both measured software trees. The only new transport is owned by CL812.
    require(role in ('parent','child') and process is None, 'mixed channels')
    release, parts = route._host(image)
    material = release._software(parts)
    q7 = module(material['program_q7.py'], release.PINS['program_q7.py'], 'program_q7')
    q7._installed(installation, peer_receipt, identities, approved)
    link = module(material['link_q5.py'], q7.LINK, 'link_q5')
    routes, view, extra = link._images(role, installation, index, files,
        material['routes_q3.py'], approved, actual, independent)
    loader = link._module(view['host_q2.py'], 'host_q2', link.HOST)
    before = tuple(sys.path)
    graph = loader.activate(role=role, index=index, files=view, expected=link.INDEX,
                            installation=installation, runtime=runtime, attest=attest_loaded)
    host, peer = routes.bind(role=role, runtime=runtime, approved=approved, actual=actual,
        index=index, files=view, graph=graph, addition=extra, attest=attest_origins)
    if role == 'parent':
        link._parent_path(sys.path, before, str(loader.LIB))
    code, review = material['realbind.py'], material['REVIEW.tsv']
    require(host.canon(q7.inventory(host.ref, code, review)) == material['CATALOG_Q7.json']
            and host.junction_o.s is peer.s, 'source catalog or graph')
    return host, peer, routes.child_fields, dict(original_code=code, review_bytes=review)


def _take_context(seed):
    global _CHILD
    require(_TAKE.acquire(False), 'spent boot')
    item, _CHILD = _CHILD, None
    require(type(seed) is int and seed == SEED and item is not None and
            item[0] == os.getpid() and item[1] == os.getppid() > 1, 'child identity')
    return item[2:]


def _input(route, runtime, supply, keys):
    fields = dict(supply(SEED))
    plan = route._local_plan(fields.pop('plan'))
    require(plan.runtime == runtime and set(fields) == set(keys.split()), 'scope or fields')
    return plan, fields


def boot06(seed):
    """Spawn target. Registered by name in both interpreters before unpickling."""
    try:
        route, guard, host, peer, child_fields, originals, runtime, supply = _take_context(seed)
        plan, fields = _input(route, runtime, supply,
            'parent_ids lifetime binding_bytes proof provider witness take journal authority receive_seconds')
        guard.child_entry(seed, host=host, peer=peer, child_fields=child_fields,
                          plan=plan, **originals, **fields)
    except BaseException:
        raise SystemExit(1) from None


def review06(route_bytes, approved, prepared, prior):
    """Optional call inside parent supply, before the retained source accepts.
    No acceptance event is created here. Only reviewed canonical bytes may return.
    """
    import junction_o
    require(junction_o.s is sys.modules['cg_supervisor_o'], 'review graph')
    plan = module(route_bytes, ROUTE, 'route06')._local_plan(approved)
    return junction_o.review(plan, prepared=prepared, prior=prior)


def _parent(route, guard, host, peer, originals, runtime, supply):
    plan, fields = _input(route, runtime, supply,
        'prepared prior accepted control observer child_ids watch archive lifetime grace max_bytes')
    for key in ('watch', 'archive'):
        value = fields[key]
        if type(value) is dict:
            fields[key] = peer.s.Root(**value)
        require(type(fields[key]) is peer.s.Root, 'root class')
    result = guard.parent_entry(host=host, peer=peer, plan=plan, boot=boot06,
                                **originals, **fields)
    require(result == dict(seed=SEED, status='ACCOUNTED'), 'parent closure')
    return result


def run06(main_name, *, role, route_bytes, parent_bytes, image, live, supply):
    """Call at file top level, in the supervisor and confined spawn bootstrap.
    Parent supply is called after activation. Child supply only after actual boot.
    No logger, CLI, fallback loader, role acquisition or source discovery.
    """
    global _CHILD
    try:
        require(_ENTER.acquire(False) and (main_name,role) in
                (('__main__','parent'),('__mp_main__','child')), 'once in role')
        require(__name__ not in ('__main__','__mp_main__') and
                sys.modules[__name__].boot06 is boot06 and callable(supply), 'trusted module')
        route = module(route_bytes, ROUTE, 'route06')
        guard = module(parent_bytes, SUPERVISOR, 'parent30h')
        live = live.copy()
        host, peer, child_fields, originals = _activate(role, route, image, **live)
        if role == 'child':
            _CHILD = (os.getpid(), os.getppid(), route, guard, host, peer,
                      child_fields, originals, live['runtime'], supply)
            return None
        return _parent(route, guard, host, peer, originals, live['runtime'], supply)
    except BaseException:
        raise SystemExit(1) from None
