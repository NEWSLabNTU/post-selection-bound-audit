"""PC-only empty spawn probe. No service, credential, authority or dataset."""
import functools
import hashlib
import json
import os
from pathlib import Path
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
Q = next(p for p in HERE.parents if p.name == 'step_q3')
SEED = 20261006
EXIT = {'good': 0, 'wrong': 43, 'late': 1}
FILES = {
    'mount06': (HERE.parent / 'mount06.py', '26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656'),
    'p09_load06': (HERE.parent / 'p09_load06.py', '5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80'),
    'routes_q3': (Q / 'routes_q3.py', 'de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec'),
    'cg_supervisor_o': (Q / 'program/cg_supervisor_o.py', 'dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d'),
    'local29p': (Q / 'oversight/local29p.py', 'c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6'),
    'bounded_q': (Q / 'oversight/bounded_q.py', '12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3'),
    'linux_q': (Q / 'oversight/linux_q.py', '462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa'),
    'cl812_live_q2': (Q / 'oversight/live_q2.py', 'b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632'),
}
LOOKUP = ('bounded_q.Member', 'cl812_live_q2._boot', 'p09_load06.loader06')
ARMED = False
case, script_hash, plan_hash = sys.argv[1:]


def event(label, **values):
    print('TRACE ' + json.dumps(dict(event=label, pid=os.getpid(), case=case, **values),
                                sort_keys=True), flush=True)


def check(name, got, want):
    event('check', key=name, observed=got, expected=want)
    if got != want:
        raise RuntimeError(name)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def source(name):
    path, pin = FILES[name]
    raw = path.read_bytes()
    check(name, digest(raw), pin)
    return raw


def define(name):
    check('fresh ' + name, name in sys.modules, False)
    verified = source(name)
    module = ModuleType(name)
    module.__file__ = str(FILES[name][0])
    sys.modules[name] = module
    exec(compile(verified, module.__file__, 'exec', dont_inherit=True), vars(module))
    return module


def resolution(kind, args):
    if kind == 'pickle.find_class':
        name = '.'.join(args)
        if name in LOOKUP:
            mod = sys.modules.get(args[0])
            event('find', name=name, armed=ARMED, registered=mod is not None and
                  args[1] in vars(mod))


def observe_load(frame, kind, fn):
    if (kind == 'c_call' and frame.f_code.co_name == '_main'
            and frame.f_globals.get('__name__') == 'multiprocessing.spawn'
            and getattr(fn, '__name__', '') == 'load'):
        event('target_load', armed=ARMED, origin=getattr(fn, '__module__', ''))
        sys.setprofile(None)


def in_prepare():
    chain = []
    frame = sys._getframe(1)
    while frame is not None:
        if frame.f_globals.get('__name__') == 'multiprocessing.spawn':
            chain.append(frame.f_code.co_name)
            if frame.f_code.co_name == '_main':
                check('target already assigned', 'self' in frame.f_locals, False)
        frame = frame.f_back
    check('in prepare before target', 'prepare' in chain and '_main' in chain, True)
    event('prepare', chain=chain)


def supply(seed):
    check('fixture only', seed, SEED)
    if __name__ == '__main__':
        return dict.fromkeys(('plan', 'watch', 'lifetime', 'grace', 'prepared', 'prior', 'accepted'))
    check('called by real loader', sys._getframe(1).f_code is
          sys.modules['p09_load06'].loader06.__code__, True)
    check('original boot above loader', sys._getframe(2).f_code is
          sys.modules['cl812_live_q2']._boot.__code__, True)
    event('child_supply', seed=seed)
    return dict.fromkeys(('plan', 'binding_bytes', 'proof', 'provider', 'witness', 'take',
                          'journal', 'authority', 'receive_seconds'))


def empty_end(*, seed):
    check('dispatch by boot', sys._getframe(1).f_code is
          sys.modules['cl812_live_q2']._boot.__code__, True)
    check('no reusable slot', sys.modules['p09_load06']._CHILD is None, True)
    check('empty end', seed, SEED)
    event('end', seed=seed)


class Empty:
    def child_fields(self, plan, seed, **fields):
        check('empty fields', plan is None and all(v is None for v in fields.values()), True)
        check('child seed', seed, SEED)
        return {}

    def parent(self, plan, seed, *, loader, **fields):
        check('empty parent', plan is None and all(v is None for v in fields.values()), True)
        check('parent seed', seed, SEED)
        check('send by name', loader is sys.modules['p09_load06'].loader06 and
              loader.__closure__ is None, True)
        sentinel = object()
        markers = {}

        def sink(root, name, data):
            check('memory only', root is sentinel and name not in markers, True)
            markers[name] = json.loads(data)

        sys.modules['local29p'].exclusive = sink
        peer = sys.modules['cl812_live_q2']
        boot = functools.partial(peer._boot, loader)
        member = sys.modules['bounded_q'].Member(target=boot, args=(seed,))
        member.begin(root=sentinel, seed=seed, entry=script_hash, lifetime=120, grace=3)
        try:
            pid = member.pid
            member.join()
            rc = member.exitcode
        finally:
            member.finish()
        event('joined', child=pid, rc=rc, markers=list(markers))
        check('marker order', list(markers), [str(seed)+'.launching', str(seed)+'.observed'])
        check('kernel observation', markers[str(seed)+'.observed'],
              dict(entry=script_hash, pid=pid, exit=rc))
        check('child exit', rc, EXIT[case])
        return rc


def offline_current(role, **image):
    check('empty image', image, {})
    check('test branch', role, 'child' if __name__ == '__mp_main__' else 'parent')
    route = define('routes_q3')
    check('supervisor only', route.SUP_LIVE, FILES['cl812_live_q2'][1])
    check('separate origin', route.SUP_LIVE != route.HOST_LIVE, True)
    names = route._clean()
    check('original aliases', list(names), ['local29p','bounded_q','linux_q','cl812_live_q2'])
    define('cg_supervisor_o')
    local, bounded, linux, peer = [define(n) for n in names]
    check('linked graph', peer.run is linux and linux.bounded_q is bounded and
          bounded.old is local and peer._boot.__module__ == route.PEER, True)
    if role == 'child':
        peer.child = empty_end
    return Empty()


def run():
    global ARMED
    is_child = __name__ == '__mp_main__'
    if is_child:
        sys.addaudithook(resolution)
        sys.setprofile(observe_load)
    event('start', branch=__name__, python=sys.version.split()[0])
    check('approved trial', case in EXIT, True)
    check('linux isolated', [sys.platform, sys.flags.isolated, sys.flags.dont_write_bytecode,
          sys.flags.no_site, sys.flags.optimize], ['linux', 1, 1, 1, 0])
    check('fixture file', digest(Path(__file__).read_bytes()), script_hash)
    check('plan file', digest((HERE/'PLAN30B.tsv').read_bytes()), plan_hash)
    if is_child:
        in_prepare()
        if case == 'late':
            event('skip_preload')
            return
    mount = define('mount06')
    check('expected adapter', mount.DIGEST, FILES['p09_load06'][1])
    entry = source('mount06' if is_child and case == 'wrong' else 'p09_load06')
    event('source', observed=digest(entry), expected=mount.DIGEST)
    # The real mount is the only publisher. Substitute the off-limits business
    # boundary only in this throwaway interpreter, after its digest check.
    original_mount = mount.mount

    def offline_mount(raw):
        mod = original_mount(raw)
        check('publisher', sys.modules.get('p09_load06') is mod, True)
        mod._current = offline_current
        return mod

    mount.mount = offline_mount
    try:
        outcome = mount.supervisor_entry(__name__, role='child' if is_child else 'parent',
                                         entry_bytes=entry, image={}, supply=supply)
    except ValueError as exc:
        if not (is_child and case == 'wrong' and str(exc) == 'wrong adapter'):
            raise
        check('rejection', str(exc), 'wrong adapter')
        check('published', 'p09_load06' in sys.modules, False)
        event('reject', reason=str(exc))
        raise SystemExit(43) from None
    if is_child:
        check('preparation returns', outcome, None)
        check('hook bound to own pid', sys.modules['p09_load06']._CHILD[0], os.getpid())
        ARMED = True
        event('armed')
    else:
        check('returned observed exit', outcome, EXIT[case])


if __name__ in ('__main__', '__mp_main__'):
    run()
