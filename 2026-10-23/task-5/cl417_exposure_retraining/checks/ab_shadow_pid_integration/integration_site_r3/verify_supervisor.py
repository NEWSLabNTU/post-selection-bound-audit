"""Offline handoff, stop barriers, and host field boundaries for the real r3 code."""

import ast
from contextlib import contextmanager
import json
import os
from pathlib import Path
import runpy
import sys
import threading
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
if os.name == 'nt':
    sys.modules['fcntl'] = SimpleNamespace()


def check(item, observed, expected):
    print(json.dumps(dict(item=item, observed=observed, expected=expected), sort_keys=True), flush=True)
    if observed != expected:
        raise SystemExit(1)


class LockFixture:
    def __init__(self):
        self.locked = False
        self.stopped = False
        self.sent = []
        self.identity = ((6301, 100, 'boot', 'pid:[20]', (6301, 1)), (6302, 101, 'boot', 'pid:[10]', (6302,)))

    @contextmanager
    def gate(self):
        assert not self.locked
        self.locked = True
        try:
            yield
        finally:
            self.locked = False

    def send(self):
        assert self.locked and not self.stopped
        self.sent.append('one-frame')

    def read(self):
        assert self.locked
        return self.identity


def handoff_cases(module):
    handoff = module['handoff']
    for mode, expected in (('normal', 'HANDED_OFF'), ('identity missing', 'UNKNOWN'),
                           ('disconnect under lock', 'HELD'), ('stop before lock', 'HELD')):
        state = LockFixture()
        want = state.identity
        if mode == 'identity missing':
            state.identity = (state.identity[0], None)
        if mode == 'stop before lock':
            state.stopped = True

        def read():
            result = state.read()
            if mode == 'disconnect under lock':
                state.stopped = True
            return result

        got = handoff(state.gate, want, read, lambda: state.stopped, state.send)
        check(mode, [got, state.sent, state.locked],
              [expected, ['one-frame'] if expected == 'HANDED_OFF' else [], False])


def broker_cases(module):
    uid, boot, namespace = 1000090, 'same-boot', 'pid:[42]'

    def process(pid, inner, uid, ns):
        return dict(pid=pid, ticks=pid + 100, boot=boot, directory_uid=uid, uids=(uid,) * 4, namespace=ns,
                    nspid=(pid, inner) if inner else (pid,), sid=pid, nssid=(pid, inner) if inner else (pid,),
                    cgroup='owned-cgroup', parent=100)

    init = process(200, 1, uid, namespace)
    peer = process(201, 2, uid, namespace)
    entry = process(202, 3, uid, namespace)
    other = process(203, 12, uid, 'pid:[other]')
    host = process(100, None, uid, 'pid:[10]')
    rows = {row['pid']: row for row in (init, peer, entry, other, host)}
    seen = []

    def reader(pid, _boot, _uid, *, owned=False):
        seen.append(pid)
        row = rows.get(pid)
        return row if owned or row is None else {**row, 'cgroup': None}

    cls = module['Broker']
    globals_ = cls.respond.__globals__
    globals_.update(snapshot=reader, target_gpu_pids=lambda: {202, 203})
    broker = cls.__new__(cls)
    broker.scope, broker.uid, broker.witness, broker.attempt = init, uid, host, 'cl417-ab-rehearsal-offline'
    broker.enabled = threading.Event()
    broker.enabled.set()
    hello = broker.respond({'op': 'hello'}, 201, uid)
    check('same-scope peer resolves both PID views', list(hello['peer']['nspid']), [201, 2])
    filtered = broker.respond({'op': 'rows', 'pids': [202, 203, 999]}, 201, uid)['rows']
    clean = all(not {'argv', 'environ', 'parent', 'cmdline'}.intersection(row) for row in filtered.values())
    check('only independently listed card PIDs and fields',
          [sorted(filtered), 999 in seen, filtered[202]['attempt'], filtered[203]['namespace'],
           filtered[203]['cgroup'], filtered[203]['nssid'], clean],
          [[202, 203], False, 'cl417-ab-rehearsal-offline', 'OUTSIDE_SCOPE', None, (), True])
    rows[201] = {**peer, 'namespace': 'pid:[wrong]'}
    try:
        broker.respond({'op': 'hello'}, 201, uid)
        accepted = True
    except ValueError:
        accepted = False
    check('single peer-namespace mismatch gets no data', accepted, False)


def projection_case():
    client = runpy.run_path(str(HERE / 'shadow_proc.py'))
    bridge = client['Bridge'].__new__(client['Bridge'])
    snapshots = iter([{6401: 'before'}, {}])
    bridge.batch = lambda selected: next(snapshots)
    raw, result = bridge.bracket(lambda: ['physical-uuid, 6401, 5, unchanged'],
                                 lambda rows: [rows[0].split(',')[1].strip()])
    check('missing after snapshot preserves raw row and exposes UNKNOWN input',
          [raw, list(result[6401])], [['physical-uuid, 6401, 5, unchanged'], ['before', None]])
    base = (HERE / 'shadow_proc_base.py').read_text(encoding='utf-8')
    original = (HERE.parent / 'integration_r2/py39/shadow_proc.py').read_text(encoding='utf-8')

    def preserved(source):
        owner = next(node for node in ast.parse(source).body if isinstance(node, ast.ClassDef) and node.name == 'Bridge')
        return {node.name: ast.dump(node) for node in owner.body if isinstance(node, ast.FunctionDef)
                and node.name in {'owner', 'same_attempt', 'claims', 'inner', 'app_bracket'}}

    check('seven-check attribution logic retained and no broad proc/environment path',
          [preserved(base) == preserved(original), 'host_proc' in base, "'environ'" in base], [True, False, False])


def main():
    handoff_cases(runpy.run_path(str(HERE / 'supervise_private_scope.py')))
    broker_cases(runpy.run_path(str(HERE / 'identity_broker.py')))
    projection_case()


if __name__ == '__main__':
    main()
