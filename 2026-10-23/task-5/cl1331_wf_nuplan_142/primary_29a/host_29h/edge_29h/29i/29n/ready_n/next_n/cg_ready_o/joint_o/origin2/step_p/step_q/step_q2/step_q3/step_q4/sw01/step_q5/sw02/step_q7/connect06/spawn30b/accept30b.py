"""Windows launcher and independent check of raw output from local WSL only."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

BASE = Path(__file__).resolve().parent
REC = BASE / 'records'
NAMES = ('accept30b.py', 'spawn30b.py', 'PLAN30B.tsv', 'SCOPE30B.txt')
SYMBOLS = ['bounded_q.Member', 'cl812_live_q2._boot', 'p09_load06.loader06']


def check(label, observed, expected):
    print(label, 'observed', observed, 'expected', expected, flush=True)
    if observed != expected:
        raise AssertionError(label)


def pins(stage):
    check('pin count', len(sys.argv) - 1, len(NAMES))
    for i, name in enumerate(NAMES, 1):
        check(stage + ' ' + name, hashlib.sha256((BASE / name).read_bytes()).hexdigest(), sys.argv[i])


def one(case, expected):
    out = REC / (case + '.out')
    err = REC / (case + '.err')
    path = BASE / 'spawn30b.py'
    linux = '/mnt/' + path.drive[0].lower() + path.as_posix()[2:]
    cmd = ['wsl.exe', '--exec', '/usr/bin/python3', '-IBS', linux, case, sys.argv[2], sys.argv[3]]
    print('PC command', cmd, flush=True)
    with out.open('xb') as stdout, err.open('xb') as stderr:
        res = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr, check=False)
    check(case + ' WSL harness exit', res.returncode, 0)
    rows = [json.loads(line[6:]) for line in out.read_bytes().splitlines() if line.startswith(b'TRACE ')]
    errors = err.read_bytes()
    print('raw files', out.name, out.stat().st_size, err.name, len(errors), flush=True)
    check('only planned case', set(r['case'] for r in rows), {case})
    starts = [r for r in rows if r['event'] == 'start']
    check('branches', [r['branch'] for r in starts], ['__main__', '__mp_main__'])
    a, b = [r['pid'] for r in starts]
    check('independent spawn pid', a != b, True)
    check('only parent and own spawn', {r['pid'] for r in rows}, {a,b})
    check('joined PID and raw exit', [(r['pid'], r['child'], r['rc']) for r in rows
                                      if r['event'] == 'joined'], [(a,b,expected)])
    child = [r for r in rows if r['pid'] == b and r['event'] != 'check']
    order = [r['event'] for r in child]
    print(case, 'parent', a, 'own child', b, 'events', order, flush=True)
    check('in preparation', order[:2], ['start','prepare'])
    finds = [(r['name'],r['armed'],r['registered']) for r in child if r['event'] == 'find']
    load = [r['armed'] for r in child if r['event'] == 'target_load']
    check('preload vs actual load', load, [] if case == 'wrong' else [case == 'good'])
    check('expected child stderr', b"No module named 'bounded_q'" in errors, case == 'late')
    check('traceback expected', b'Traceback (most recent call last)' in errors, case == 'late')
    if case == 'good':
        check('before target and dispatch', order, ['start','prepare','source','armed',
              'target_load','find','find','find','child_supply','end'])
        check('original symbols ready', sorted(finds), sorted((x,True,True) for x in SYMBOLS))
        check('first type', finds[0][0], SYMBOLS[0])
        check('member', child[-1]['seed'], 20261006)
    elif case == 'wrong':
        check('reject before publication and target', order, ['start','prepare','source','reject'])
        check('reason', child[-1]['reason'], 'wrong adapter')
        check('wrong digest only', child[2]['observed'] != child[2]['expected'], True)
    else:
        check('missing before target', order, ['start','prepare','skip_preload','target_load','find'])
        check('unavailable first type', finds, [('bounded_q.Member',False,False)])
    print('PASS', case, 'child raw exit', expected, flush=True)


if __name__ == '__main__':
    pins('before')
    for name, rc in [('good',0), ('wrong',43), ('late',1)]:
        one(name, rc)
    pins('after')
    print('PASS local empty spawn only')
