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

INSTALL = '077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38'
INDEX = '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
HOST = '490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7'
ROUTES = 'de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec'
PEER = '09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f'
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
