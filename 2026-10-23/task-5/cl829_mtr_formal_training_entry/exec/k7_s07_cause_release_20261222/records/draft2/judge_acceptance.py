"""Compares the outputs of run_acceptance.sh with the expectations of ACCEPTANCE_K7CAUSE07_PC.md.  usage: judge_acceptance.py OUT_DIR"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
text = lambda n: (OUT / (n + '.txt')).read_text(encoding='utf-8', errors='replace')
bad = 0


def row(name, ok, note=''):
    global bad
    bad += not ok
    print('PASS' if ok else 'FAIL', name, note)


def lines(n, event):
    return [d for d in (json.loads(x) for x in text(n).splitlines() if x.startswith('{')) if d['event'] == event]


def refused(n, words):
    e = lines(n, 'error')
    return len(e) == 1 and words in e[0]['reason'] and 'rc 1' in text(n) and not lines(n, 'end')


def verdict(n):
    t = text(n)
    export = json.loads(next(x for x in t.splitlines() if x.startswith('EXPORT '))[7:])
    return ''.join('+' if ('PASS F%d\n' % i) in t else '-' for i in range(1, 6)), export


launch = text('launch')
seen = re.findall(r'^(ok|WRONG) (\w+):', launch, re.M)
row('P1 P2 send script', sorted(n for v, n in seen if v == 'ok') == sorted('good host exists tampered nofile short unread disk mainfails controlfails'.split()) and len(seen) == 10, '%d cases' % len(seen))
row('P3 stored ledger', bool(lines('plain_main', 'end')) and refused('header_main', 'stored header digest'))
row('P4 model and flags', refused('identity_main', 'model or flags differ') and refused('flags_main', 'model or flags differ'))
w = lines('wait_control', 'waiting for memory')
row('P5 memory', refused('memory_main', 'insufficient or unknown') and len(w) == 2 and bool(lines('wait_control', 'end')) and lines('plain_main', 'card')[0]['free_mib'] == 14336)
passes = {p['variant']: p for n in ('plain_main', 'plain_control') for p in lines(n, 'pass')}
tested = lines('plain_main', 'windows')[0]['tested']
row('P6 query order', len(passes) == 3 and all(p['order_checks'] == 12 * tested and p['order_not_unique'] == 0 for p in passes.values()) and refused('order_main', 'query order'), '%d windows' % tested)
kinds = {v: sorted(k.split()[1] for k in p['calls']) for v, p in passes.items()}
row('P7 functions in use', kinds == {'original32': [], 'formula64': ['float64'] * 2, 'formula32': ['float32'] * 2} and refused('nohook_control', 'attention functions used'))
plain, ex = verdict('plain_report')
row('P8 F1', plain == '+++++' and 'cause established' in text('plain_report') and verdict('weights_report')[0] == '-++++' and 'NOT established' in text('weights_report'))
row('P9 F3 F4', verdict('leak_report')[0] == '++--+' and 'NOT established' in text('leak_report'))
k = verdict('kernel_report')
row('P10 control', ex['control_reading'].startswith('gap follows') and k[0] == '+++++' and k[1]['control_reading'].startswith('implementation not separated'))
row('P11 once', refused('again_main', 'File exists'))
row('P12 no window names', not any(re.search(r'toy-window|toy\d+-', x) for f in OUT.glob('*.txt') if f.name not in ('make.txt',) for x in f.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith(('{', 'EXPORT', 'PASS', 'FAIL', 'VERDICT'))))
print('ACCEPTANCE', 'FAIL' if bad else 'PASS', 12 - 1 - bad, 'of 11')
sys.exit(bad > 0)
