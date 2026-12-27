"""Two-card control: may one seed be split over both cards of 118?  The rule of seed 06 (judge_checks.py, K4): the 32 check windows give bitwise the same
five outputs on GPU1 and GPU0, in the formal and in the certificate packing.   usage: python -B judge_k4.py K4f.json K4c.json PASS_FILE     (no arguments: self-test)
PASS_FILE is written only if both pairs hold; the production chain uses the second card only if that file exists.  Exit 0 yes, 1 no."""
import copy
import json
import sys
from pathlib import Path

ACTIONS = 18832


def holds(f, c):
    want = ((f, 128, 'gpu1_formal_off', 'gpu0_formal_off'), (c, 1, 'gpu1_cert_off', 'gpu0_cert_off'))
    return [bool(d and d.get('comparable') and d['actions'] == ACTIONS and d['bitwise_equal_actions'] == ACTIONS and d['all_equal'] and d['windows'] == 32 and d['a']['batch'] == d['b']['batch'] == size
                 and Path(d['a']['dir']).name.startswith(a) and Path(d['b']['dir']).name.startswith(b)) for d, size, a, b in want]


def selftest():
    d = lambda size, a, b: dict(comparable=True, actions=ACTIONS, bitwise_equal_actions=ACTIONS, all_equal=True, windows=32, a=dict(dir='/x/' + a, batch=size), b=dict(dir='/x/' + b, batch=size))
    f, c = d(128, 'gpu1_formal_off_s08', 'gpu0_formal_off_s08'), d(1, 'gpu1_cert_off_s08', 'gpu0_cert_off_s08')
    ok = {'both packings equal': holds(f, c) == [True, True]}
    one = copy.deepcopy(c)
    one.update(bitwise_equal_actions=ACTIONS - 1, all_equal=False)
    ok['must fail: one certificate action differs'] = holds(f, one) == [True, False]
    ok['must fail: a pair is missing'] = holds(f, None) == [True, False]
    ok['must fail: both ledgers of one card'] = holds(d(128, 'gpu1_formal_off_s08', 'gpu1_formal_off_s08'), c) == [False, True]
    ok['must fail: the formal pair given twice'] = holds(f, f) == [True, False]
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        d = [json.loads(Path(p).read_text(encoding='utf-8')) if Path(p).is_file() else None for p in sys.argv[1:3]]
        h = holds(*d)
        for n, x, y in zip(('K4f', 'K4c'), h, d):
            print('PASS' if x else 'FAIL', n, 'missing' if not y else 'equal %s of %s' % (y.get('bitwise_equal_actions'), y.get('actions')))
        if all(h):
            with open(sys.argv[3], 'x', encoding='utf-8') as f:
                f.write('two-card control holds\n')
        sys.exit(0 if all(h) else 1)
