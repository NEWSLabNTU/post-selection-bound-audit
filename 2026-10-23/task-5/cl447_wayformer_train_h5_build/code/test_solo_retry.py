"""Scheduler simulation of run_all: batch A is killed twice; its 2nd retry must run strictly alone, start before the rest
of the queue, and the driver must terminate with every batch passed; a 3rd kill must stop.  argv: <driver.py>"""
import importlib.util
import sys
import tempfile
import threading
import time
from pathlib import Path

sys.dont_write_bytecode = True


def simulate(path, nbatch, kills_a, start_lanes, kills_last=0):
    spec = importlib.util.spec_from_file_location('drv', path)
    d = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(d)
    real = time.sleep
    d.time = type('T', (), {'sleep': staticmethod(lambda s: real(0.002)), 'time': staticmethod(time.time),
                            'time_ns': staticmethod(time.time_ns), 'strftime': staticmethod(time.strftime)})
    tmp = Path(tempfile.mkdtemp())
    (tmp / 'LANES').write_text(str(start_lanes))
    ids = ['B%d' % i for i in range(nbatch)]
    killed = {ids[0]: kills_a, ids[-1]: kills_a if nbatch == 1 else kills_last}
    running, done, starts = set(), set(), []
    count = {}
    mu = threading.Lock()

    class FakeBatch:
        def __init__(self, env, entry):
            self.b = entry['batch_id']

        def execute(self):
            with mu:
                running.add(self.b)
                count[self.b] = count.get(self.b, 0) + 1
                starts.append((self.b, count[self.b], set(running)))
            real(0.05 if self.b == ids[0] else 0.08)
            with mu:
                running.discard(self.b)
                if count[self.b] <= killed.get(self.b, 0):
                    return {'status': 'FAILED', 'batch_id': self.b, 'attempt': count[self.b], 'killed': True}
                done.add(self.b)
            return {'status': 'PASS'}

    d.Batch = FakeBatch
    d.passed = lambda env, b: b in done
    d.failed_unresolved = lambda env, b: False
    d.external_kill = lambda rx: rx.get('killed', False)
    d.kill_snapshot = lambda env, rx: {}
    d.other_shells = lambda env: sorted(running)
    d.mem_available = lambda: 1 << 40
    d.log = lambda **kw: None
    env = type('E', (), {})()
    env.runtime = tmp
    env.cfg = {'batches': [{'batch_id': b} for b in ids], 'lanes_file': 'LANES', 'auto_retry_external_kill': 2,
               'second_lane_min_mem_available': 0}
    env.space_reading = lambda *a: None
    box = {}
    th = threading.Thread(target=lambda: box.update(rc=d.run_all(env, set(ids))), daemon=True)
    th.start()
    th.join(8)
    return {'ids': ids, 'ended': not th.is_alive(), 'rc': box.get('rc'), 'done': done, 'starts': starts}


def check(r, victim, kills):
    bad = []
    if not r['ended']:
        bad.append('driver hung')
    mine = [i for i, s in enumerate(r['starts']) if s[0] == victim]
    if kills >= 3:
        if len(mine) != 3 or victim in r['done'] or r['rc'] != 1:
            bad.append('third kill did not stop')
    elif r['done'] != set(r['ids']):
        bad.append('batches not all passed')
    if kills >= 2:
        if len(mine) < 3:
            bad.append('solo retry never started')
        else:
            i = mine[2]
            if r['starts'][i][2] != {victim}:
                bad.append('solo retry not alone at start')
            between = [s[0] for s in r['starts'][mine[1] + 1:i]]
            if len(between) > 2:
                bad.append('%d batches claimed while the solo retry waited' % len(between))
            if i + 1 < len(r['starts']) and victim in r['starts'][i + 1][2]:
                bad.append('another batch started during the solo retry')
    return bad


cases = [('no kill', 5, 0, 2, 0), ('one kill', 5, 1, 2, 0), ('two kills, long queue', 8, 2, 2, 0), ('two kills, one batch', 1, 2, 2, 0),
         ('two kills, one lane', 5, 2, 1, 0), ('two kills of last batch', 4, 0, 2, 2), ('three kills', 5, 3, 2, 0)]
failed = 0
for name, n, ka, ln, kl in cases:
    r = simulate(sys.argv[1], n, ka, ln, kl)
    victim, kills = (r['ids'][-1], kl) if kl else (r['ids'][0], ka)
    bad = check(r, victim, kills)
    failed += bool(bad)
    print('%-26s %s' % (name, '; '.join(bad) or 'OK'), flush=True)
print('failed', failed, 'of', len(cases), flush=True)
import os
os._exit(1 if failed else 0)
