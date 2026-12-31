"""P09 29Q5. Import only from an independently measured software bootstrap.

No CLI, permissions or credential acquisition. All bytes and socket pins come
from the authenticated original services. One role in a fresh interpreter.
Any exception consumes this attempt. Never recover by using a different root.
"""
import hashlib
import json
import sys
from threading import Lock
from types import ModuleType

INSTALL = '86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b'
INDEX = 'e87c4dbb67ab91e2731505aa20572f73e149cdc13c2ff2837a2164e966d9b9e1'
HOST = '1b9091d5b566286c8095bddbb2f37497e5614b4d4fee53e0f17682b42294bc44'
ROUTES = '198ffcdd08489afceefa1110df749c1bc1eb36ee1717bd7ee010140faa4414a0'
PEER = '25d73dd3cb3e435a56e217916abfd01293cd949479bfa608d0cdf900ce8ebd03'
_ONCE = Lock()


def _require(condition, name):
    if not condition:
        raise ValueError(name)


def _pin(raw, expected, name):
    _require(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == expected, name)


def _module(raw, name, expected):
    _pin(raw, expected, name)
    unit = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def _installed(installation, index):
    _pin(installation, INSTALL, 'SW01 receipt')
    _pin(index, INDEX, 'SW01 index')
    return json.loads(index)['root']


def read_program(*, installation, index, host_bytes):
    """Software owner only, on a separately authorized readback. No peer path."""
    _installed(installation, index)
    host = _module(host_bytes, 'host_q2', HOST)
    return host.read_image(index=index, expected=INDEX, installation=installation)


def _images(role, installation, index, files, route_bytes, approved, actual, independent):
    root = _installed(installation, index)
    _require(role in ('holder', 'parent', 'child', 'source'), 'role')
    route = _module(route_bytes, 'routes_q3', ROUTES)
    a, _ = route.roots(approved, actual)
    _require(str(a) == root, 'program origin')
    _require(type(files) is dict, 'program files')
    view = files.copy()
    route.host_files(index, view)
    if role == 'holder':
        _require(independent is None, 'holder separation')
        return route, view, None
    _require(type(independent) is tuple and len(independent) == 2, 'independent handoff')
    manifest, blobs = independent
    _pin(manifest, PEER, 'independent manifest')
    _require(type(blobs) is dict, 'independent files')
    blobs = blobs.copy()
    _require(set(route.EXTRA) <= blobs.keys(), 'independent members')
    extras = {k: blobs[k] for k in route.EXTRA}
    shared = route.concordance(index, view, manifest, extras)
    # If the approved installer supplies its own copies, verify every one.
    # Never execute a second copy of any shared module.
    for name in blobs.keys() - set(extras):
        _require(name in shared and type(blobs[name]) is bytes and
                 blobs[name] == view[name], 'independent common')
    return route, view, (manifest, extras)


def _parent_path(path, before, lib):
    # Allow only the new trailing entry from host_q2.activate. No repair
    # of a contaminated initial path, no edits to installed sources.
    _require(lib not in before and tuple(path) == before + (lib,), 'parent path')
    path.pop()


def _channels(role, graph, peer, process):
    if role not in ('parent', 'child'):
        _require(process is None, 'no supervisor channels')
        return None
    _require(type(process) is tuple and len(process) == 4, 'channel inputs')
    operator, supervisor, credential_pins, sockets = process
    c = graph['custody2']
    _require(type(credential_pins) is dict and set(credential_pins) == set(c.ROLES)
             and all(type(row) is tuple and len(row) == 3
                     for row in credential_pins.values()), 'peer pins')
    peers = {role_name: c.Peer(*row) for role_name, row in credential_pins.items()}
    # The existing constructor checks effective UID, separation, exact
    # kernel peer credentials, noninheritability and a finite timeout.
    channels = peer.channels(operator=operator, supervisor=supervisor, peers=peers,
                             sockets=sockets)
    _require(type(channels) is c.Channels, 'supervision graph')
    return channels


def connect(*, role, runtime, installation, index, files, route_bytes, approved, actual,
            independent, attest_loaded, attest_origins, process):
    """Protected loader only, before any consumer is handed a live object.

    Roots, current measured images, bootstrap and credential providers require
    independent authentication. The installation record is never a runtime pin.
    No channel descriptors enter spawn arguments. For child bootstrap arrange
    this hook before resolving the spawn target in the new interpreter.
    """
    _require(_ONCE.acquire(False), 'fresh process')
    route, view, extra = _images(role, installation, index, files, route_bytes,
                                  approved, actual, independent)
    host = _module(view['host_q2.py'], 'host_q2', HOST)
    before = tuple(sys.path)
    graph = host.activate(role=role, index=index, files=view, expected=INDEX,
                          installation=installation, runtime=runtime, attest=attest_loaded)
    h, peer = route.bind(role=role, runtime=runtime, approved=approved, actual=actual,
                         index=index, files=view, graph=graph, addition=extra,
                         attest=attest_origins)
    if role == 'parent':
        _parent_path(sys.path, before, str(host.LIB))
    channels = _channels(role, graph, peer, process)
    return h, peer, channels, (route.child_fields if role == 'child' else None)
