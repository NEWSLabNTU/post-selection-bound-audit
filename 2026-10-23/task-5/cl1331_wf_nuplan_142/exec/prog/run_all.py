"""PC. The whole order: history out, three forwards on 142 by themselves, three returns.
usage: python run_all.py PUMP.json [walk]
Safe to start again after a dropped line: finished legs are read from both hosts and kept,
a leg that is still running on both hosts is waited for.
A return starts as soon as its forward has exit 0 and done, while the next seed computes.
With `walk` the planned W3 refusals run after return 07 and before return 08.
No new transfer starts while the Lab Drive mount is down on either host. The forwards go on.
A failed transfer or forward ends this program. Nothing is retried on its own."""
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pump

P = pump.Pump(sys.argv[1])
walk = 'walk' in sys.argv[2:]
SEEDS = ('s20261006', 's20261007', 's20261008')


def say(*a):
    print(time.strftime('%F %T'), *a, flush=True)


def leg_state(stage):
    """done, running, or new. Anything else stops here."""
    s = [P.show(h, 't:' + stage) for h in ('241', '142')]
    codes = [x['exit'] and x['exit']['exit'] for x in s]
    if codes == [0, 0] and all(x['done'] and not x['stop'] for x in s):
        return 'done'
    if all(x['permit'] and not x['stop'] for x in s) and all(c in (None, 0) for c in codes):
        return 'running'
    if any(x['permit'] or x['access'] or x['exit'] for x in s):
        raise SystemExit('leg %s is half done, exits %s. Retire both sides first.' % (stage, codes))
    return 'new'


def wait_mounts(folder=None):
    before = None
    while True:
        m = P.mounts(folder) if folder else P.mounts()
        if m != before:
            say('mounts', m, '' if set(m.values()) == {'up'} else 'no transfer is started')
            before = m
        if set(m.values()) == {'up'}:
            return
        time.sleep(60)


for stage in ('project',) + SEEDS:
    if stage != 'project':
        gap = 10
        while True:
            f = P.show('142', stage)
            if f['exit'] is not None:
                break
            time.sleep(gap)
            gap = min(gap * 1.3, 120)
        say('forward', stage, 'exit', f['exit']['exit'], 'done', (f['done'] or '')[:12])
        if f['exit']['exit'] != 0 or f['stop'] or f['exit']['done_sha256'] != f['done']:
            raise SystemExit('forward stopped, nothing further is started')
    if walk and stage == 's20261008' and not (P.req / 'neg_w3.txt').exists():
        r = subprocess.run([sys.executable, str(HERE.parent / 'checks/accept.py'), sys.argv[1], 'neg_w3'],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (P.req / 'neg_w3.txt').write_bytes(r.stdout)
        say('planned W3 refusals\n' + r.stdout.decode())
        if r.returncode:
            raise SystemExit('W3 cases differ from the plan')
    state = leg_state(stage)
    if state != 'new':
        say(state, stage)
    if state == 'new':
        wait_mounts()
    if state != 'done' and not (P.leg(stage) if state == 'new' else P.finish(stage)):
        raise SystemExit('leg failed: ' + stage)
    say('leg finished', stage)
say('ALL DONE')
