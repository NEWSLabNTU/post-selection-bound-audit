"""P06 29J. Review-only sibling interpreter callback. No startup or transport.
The future holder authenticates the baseline and the environment receipt.
All exceptions mean HOLD. Only a successful full result may reach the receiver.
"""
from importlib.machinery import PathFinder
from pathlib import PurePosixPath
import os
import socket
import sys

LIBS = ('numpy','h5py')


class Hold(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Hold(reason)


class Sibling:
    """For a separately authorized short-lived worker environment only."""
    synthetic = False

    def __init__(self, runtime, original):
        self.context = runtime.LinuxContext
        self.witness = original

    def identity(self):
        return socket.gethostname(), sys.executable, sys.version.split()[0]

    def clean_start(self):
        return not any(k.split('.')[0] in LIBS for k in sys.modules)

    def resolve(self, name, search):
        spec = PathFinder.find_spec(name, search)
        need(spec is not None and spec.name == name and spec.origin, 'unresolved')
        return spec.origin

    def location(self, path):
        return os.path.realpath(path, strict=True)

    def loaded(self, name):
        module = sys.modules.get(name)
        need(module is not None and module.__spec__ is not None, 'library_absent')
        return (module.__spec__.name, module.__spec__.origin, module.__file__, module.__version__)

    def top(self, bundle):
        return [bundle, *sys.path[1:]]

    def actual_search(self, bundle):
        return sys.path[0] == bundle


def _reference(runtime, admin, receiver, expected, reviewed, origin):
    # No filling a missing independent value from local observations.
    need(type(expected) is dict and expected.get('scope') == reviewed['scope']
         and admin.pin(expected) == reviewed['env_pin'], 'reference')
    scope = reviewed['scope']
    need(all(scope.get(k) == v for k,v in receiver.SCOPE.items())
         and type(scope['seed']) is int and
         (set(scope) == set(receiver.SCOPE) or
          (set(scope) == set(receiver.SCOPE) | {'issue','lease'} and
           admin.text(scope['issue']) and admin.text(scope['lease']))), 'scope')
    need(admin.text(expected['origin']) and admin.text(origin) and
         expected['origin'] != origin, 'independence')
    env = receiver._runtime(admin, dict(interpreter=runtime.PYTHON), expected['runtime'])
    need(env['host'] == reviewed['host'] and reviewed['python'] == runtime.PYTHON, 'host_python')
    for rec in [env['python'], *env['modules'].values()]:
        for field in ('path','real'):
            p = PurePosixPath(rec[field])
            need(p.root == '/' and '..' not in p.parts and str(p) == rec[field], 'absolute')
    return env


def _predict(runtime, env, members, backend):
    need(backend.context.compatible() and backend.context.clear(), 'worker_context')
    need(backend.clean_start(), 'library_preloaded')
    need(backend.identity() == (env['host'],runtime.PYTHON,env['versions']['python']), 'identity')
    need(backend.location(runtime.PYTHON) == env['python']['real'], 'interpreter_real')
    # Mirror measure's future sys.path[0]. Never import a business parent.
    top = backend.top(runtime.BUNDLE)
    need(top[0] == runtime.BUNDLE and tuple(top[1:4]) == runtime.ROOTS, 'search_roots')
    outer = dict(zip(runtime.OUTER, (
        runtime.ROOTS[1]+'/cl149_gate.py', runtime.ROOTS[2]+'/cl131/__init__.py',
        runtime.ROOTS[2]+'/cl131/common.py', runtime.ROOTS[2]+'/cl131/scoring.py')))
    for name in (*LIBS, *runtime.INNER, *runtime.OUTER):
        rec = env['modules'][name]
        parent = name.rpartition('.')[0]
        search = [str(PurePosixPath(env['modules'][parent]['path']).parent)] if parent else top
        if name in runtime.INNER:
            rel = runtime._member(name)
            need(rec['path'] == rec['real'] == runtime.BUNDLE+'/'+rel and
                 rec['sha256'] == members[rel], 'member')
        if name in outer:
            need(rec['path'] == rec['real'] == outer[name], 'outer')
        need(backend.resolve(name, search) == rec['path'] and
             backend.location(rec['path']) == rec['real'], 'resolution')


def _match(src, files, expected, reviewed, origin, deployed, make_backend):
    need(deployed is True, 'deployment')
    runtime = src.module(files,'runtime06.py')
    admin = src.module(files,'admin_link.py')
    receiver = src.module(files,'receive06.py')
    env = _reference(runtime,admin,receiver,expected,reviewed,origin)
    first = src.checked(files,'01_s06_f3.in')
    raw = src.checked(files,'witness.py')
    members = runtime._fixed(first,raw)
    backend = make_backend(runtime,src.module(files,'witness.py'))
    _predict(runtime,env,members,backend)
    got = runtime.runtime_observed(runtime.BUNDLE, first_template=first,
                    witness_bytes=raw, witness=backend.witness, context=backend.context)
    need(backend.actual_search(runtime.BUNDLE) and backend.context.compatible()
         and backend.context.clear(), 'search_after')
    for name in LIBS:
        rec = got['modules'][name]
        need(backend.loaded(name) == (name,rec['path'],rec['path'],got['versions'][name])
             and backend.location(rec['path']) == rec['real'], 'load_origin')
    # This includes all digests, both kinds of paths, all versions, and host.
    admin.runtime_reference(expected, reviewed, dict(origin=origin,runtime=got))
    need(backend.identity() == (got['host'],got['python']['path'],got['versions']['python'])
         and backend.location(got['python']['path']) == got['python']['real'], 'identity_after')
    return dict(kind='SYNTHETIC_ONLY' if backend.synthetic else 'SIBLING_ONLY',
                origin=origin, scope=reviewed['scope'], runtime=got, loaded=LIBS,
                resolved_only=runtime.INNER+runtime.OUTER, scoring_process_attested=False)


def sibling(src, files, expected, reviewed, origin, *, deployed):
    """Only this fixed implementation is eligible for future separate release."""
    return _match(src,files,expected,reviewed,origin,deployed,Sibling)


def simulate(src, files, expected, reviewed, origin, *, deployed, fake):
    def synthetic(runtime, original):
        need(fake.synthetic is True and fake.witness is not original, 'simulation')
        return fake
    return _match(src,files,expected,reviewed,origin,deployed,synthetic)
