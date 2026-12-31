"""P07 dev / F3 only. Unissued. Requires a separately authenticated keeper.
External review must protect the control directory and approved import roots
from modification throughout the launch. There is no built-in issuer.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from types import ModuleType
from importlib.machinery import SourceFileLoader

ROOT = Path('/home/thsxw/cl829_mtr_scoring/site_20261225')
STEP = '03_s07_f3'
CONTROL = ROOT / 'dev0607_control' / STEP
BUNDLE = ROOT / 'r3/bundle_s07/candidate_01'
ENTRY = str(BUNDLE / 'scoring_entries.py')
REQUEST = str(CONTROL / 'request.json')
LOCKS = {
    "current_707.py": "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868",
    "before_07_b.py": "b9cf926196b3b1b095eaa764f29c15359d7191790ff7d4b36ee0782b208b8467",
    "witness.py": "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158",
    "release_707.py": "9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f",
    "software_707.py": "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7",
    "runtime_707.py": "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f",
    "route_7.py": "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
}
MANIFEST = 'f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a'
ENTRY_PIN = 'c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3'
SCOPE = dict(step=STEP, seed=20261007, purpose='minimum_usability_gate')


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(s):
    return type(s) is str and re.fullmatch('[a-f0-9]{64}', s) and s != '0' * 64


def read(name):
    path = CONTROL / name
    need(path.resolve(strict=True) == path and path.is_file(), 'control file')
    return path.read_bytes()


def load(name, expected):
    data = read(name)
    need(digest(expected) and sha(data) == expected, 'support ' + name)
    module = ModuleType('_p06_' + name[:-3])
    module.__file__ = str(CONTROL / name)
    exec(compile(data, module.__file__, 'exec', dont_inherit=True), vars(module))
    return module


def ticket(argv, pid, parent):
    need(len(argv) == 4 and argv[0] == './link07_b.py', 'invocation')
    _, start, pp, keeper_pin = argv
    need(digest(start) and digest(keeper_pin), 'pins')
    need(pp == str(parent) and parent > 0 and pid > 0 and pid != parent, 'launcher')
    return dict(start=start, parent=parent, pid=pid, keeper_pin=keeper_pin, step=STEP)


def bind(t, grant, checked, raw, encode):
    # Authenticated issue and approval come only from the external authority.
    need(set(grant) == {'issued','issue','spec','keeper_pin','inputs','payload','documents'}, 'grant')
    issued = grant['issued']
    need(set(issued) == set('reference scope parent request_path request worker start issue_pin'.split())
         and all(digest(issued[k]) for k in ('reference','worker','start','issue_pin','request'))
         and digest(grant['spec']) and grant['keeper_pin'] == t['keeper_pin'], 'attestation')
    need(issued['scope'] == checked['environment']['scope'] == SCOPE
         and type(issued['scope']['seed']) is int and issued['reference'] == checked['reference']
         and issued['request_path'] == REQUEST and issued['parent'] == t['parent']
         and type(issued['parent']) is int and issued['start'] == t['start']
         and type(grant['issue']) is str and re.fullmatch('[a-zA-Z0-9_-]+', grant['issue']), 'link')
    worker, spec_raw, proof_raw = raw('worker.sh'), raw('start.spec.json'), raw('attempt/START.json')
    need(sha(worker) == issued['worker'] and sha(spec_raw) == grant['spec']
         and sha(proof_raw) == issued['start'], 'observed pins')
    spec, proof = json.loads(spec_raw), json.loads(proof_raw)
    rt = checked['environment']['runtime']
    need(spec['control'] == str(CONTROL) and spec['bundle'] == str(BUNDLE)
         and spec['mode'] == 'f3' and spec['split'] == 'dev' and spec['step'] == STEP
         and spec['seed'] == SCOPE['seed'] and type(spec['seed']) is int
         and spec['issue'] == grant['issue'] and spec['request'] == issued['request']
         and spec['manifest'] == MANIFEST and digest(spec['formal']['sha256'])
         and spec['expected_runtime'] == rt and len(spec['members']) == 24
         and spec['members']['scoring_entries.py'] == ENTRY_PIN
         and rt['modules']['scoring_entries']['path'] == ENTRY
         and rt['modules']['scoring_entries']['sha256'] == ENTRY_PIN, 'spec')
    rows = [dict(relative=k, expected=v, actual=v) for k, v in sorted(spec['members'].items())]
    probe, ns = proof['probe_pid'], proof['time_ns']
    need(type(probe) is int and probe > 0 and probe not in (t['pid'], t['parent'])
         and type(ns) is int and ns > 0, 'probe')
    expected = dict(schema='launcher-pre-entry-v1', issue=grant['issue'], step=STEP,
        seed=SCOPE['seed'], mode='f3', request=issued['request'], worker=issued['worker'],
        spec=grant['spec'], formal=spec['formal']['sha256'], bundle=str(BUNDLE),
        manifest=MANIFEST, members=rows, runtime=rt, launcher_pid=t['parent'],
        probe_pid=probe, time_ns=ns)
    need(encode(expected) == proof_raw, 'start receipt')
    return issued


def enter(t, grant, checked, admin, adapter, witness, keeper, *, platform, raw=read):
    issued = bind(t, grant, checked, raw, witness.encode)
    api = platform.interpreter
    need(api.argv == [ENTRY] and api.path[0] == str(BUNDLE) and api.gettrace() is None, 'before arm')
    identity = platform.identity()
    need(identity[:2] == (t['pid'], t['parent']), 'worker identity')
    main = ModuleType('__main__')
    main.__file__ = ENTRY
    main.__loader__ = SourceFileLoader('__main__', ENTRY)
    api.modules['__main__'] = main
    state = []
    stamp = witness.encode([t, issued, checked])
    def durable(buf):
        need(not state and api.argv == [ENTRY] and identity == platform.identity(), 'publication')
        echoed = witness.publish(CONTROL / 'attempt/ENTRY.json', buf)
        need(echoed == buf, 'entry readback')
        state.append(sha(buf))
        return echoed
    def arguments():
        need(len(state) == 1 and api.argv == [ENTRY], 'before confirmation')
        # Independent keeper rechecks the exact attempt and acknowledges its durable record.
        ack = keeper.confirm(dict(t), issued['issue_pin'], state[0])
        need(ack == (issued['issue_pin'], state[0]) and identity == platform.identity()
             and witness.encode([t, issued, checked]) == stamp, 'keeper confirmation')
        state.append('released')
        return ('f3', REQUEST, issued['request'])
    code = adapter.arm(checked, issued, admin=admin, write_once=durable,
                       original_args=arguments, platform=platform)
    need(code.co_filename == ENTRY and api.argv == [ENTRY] and api.modules['__main__'] is main
         and identity == platform.identity() and not state, 'armed')
    exec(code, vars(main))
    need(len(state) == 2 and state[1] == 'released', 'entry boundary')


def connect(t, support, keeper, *, raw=read):
    """The trusted holder owns both callbacks. It must retain the pair as exact bytes."""
    base, adapter, witness, origin, software, monitor, route = support
    need(callable(getattr(keeper, 'keep_companion', None)), 'companion keeper')
    grant = keeper.checkout(dict(t))
    token = grant['issued']['issue_pin']
    proof = keeper.software(dict(t), token)
    site=software.pinned(proof['site'],proof['site_pin'],'independent site')
    route.check_site(site,STEP,token)
    claim=keeper.lineage07(dict(t), token)
    need(route.lineage07(grant,t,proof['site_pin'],claim)==token,'07 handoff')
    admin, checked, approved = monitor.prepare(base, software, origin, raw('RELEASE_4.json'),
        raw('BASE_707.in.json'), grant, proof)

    def retain(record, context):
        need(token == grant['issued']['issue_pin'], 'companion attempt')
        return keeper.keep_companion(dict(t), token, record, context)

    observed = monitor.Runtime(adapter, software, origin, approved, retain)
    return grant, checked, admin, observed


def main():
    need(sys.platform == 'linux' and sys.flags.dont_write_bytecode and Path.cwd() == CONTROL
         and Path(__file__).resolve(strict=True) == CONTROL / 'link07_b.py'
         and sys.path[0] == str(CONTROL), 'entry context')
    t = ticket(sys.argv, os.getpid(), os.getppid())
    sys.argv[:] = [ENTRY]
    sys.path[0] = str(BUNDLE)
    support = [load(name, pin) for name, pin in LOCKS.items()]
    keeper = load('keeper07.py', t['keeper_pin'])
    grant, checked, admin, observed = connect(t, support, keeper)
    adapter, witness = support[1:3]
    enter(t, grant, checked, admin, observed, witness, keeper, platform=adapter.LocalSoftware)


if __name__ == '__main__':
    main()
