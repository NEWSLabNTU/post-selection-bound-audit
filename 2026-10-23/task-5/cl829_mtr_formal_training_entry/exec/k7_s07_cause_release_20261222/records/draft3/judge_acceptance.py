"""Compares the outputs of run_acceptance.sh with the expectations of ACCEPTANCE_K7CAUSE07_PC.md.  usage: judge_acceptance.py OUT_DIR"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
ROWS = 14
text = lambda n: (OUT / (n + '.txt')).read_text(encoding='utf-8', errors='replace')
seen = {}


def row(n, name, ok, note=''):
    seen[n] = bool(ok)
    print('PASS' if ok else 'FAIL', 'P%d' % n, name, note)


def lines(n, event):
    return [d for d in (json.loads(x) for x in text(n).splitlines() if x.startswith('{')) if d['event'] == event]


def refused(n, words):
    e = lines(n, 'error')
    return len(e) == 1 and words in e[0]['reason'] and text(n).rstrip().endswith('rc 1') and not lines(n, 'end') and not lines(n, 'pass')


def verdict(n):
    t = text(n)
    export = json.loads([x for x in t.splitlines() if x.startswith('EXPORT ')][-1][7:])
    marks = ''.join('+' if ('PASS F%d\n' % i) in t else '-' if ('FAIL F%d\n' % i) in t else '?' for i in range(1, 6))
    line = [x for x in t.splitlines() if x.startswith('CONTROL ')][-1][8:]
    established = 'VERDICT cause established: single-precision rounding, amplified by map selection\n' in t
    assert line == export['control_reading'] and established == (export['historical_rule'] != 'cause NOT established') == all(export['criteria'].values())
    return marks, established, line.split(':')[0], export['control']['listed_again'], export


sent = {n: (v, int(f), int(i)) for v, n, f, i in re.findall(r'^(ok|WRONG) (\w+): .* files (\d+) \(expected \d+\), ISSUED (\d+)$', text('launch'), re.M)}
good = lambda names, files=None, issued=None: all(sent.get(n, ('', 0, 0))[0] == 'ok' and (files is None or sent[n][1] == files) and (issued is None or sent[n][2] == issued) for n in names.split())
row(1, 'checks before the first write', good('good', issued=1) and good('host tampered nofile nodrive short unread disk', 0, 0))
row(2, 'cut-off send', good('cut', 0, 0))
row(3, 'end line', good('good mainfails controlfails', issued=1))
row(4, 'sent again', good('resume_main resume_control', issued=1) and good('alive finished foreign', issued=0) and len(sent) == 16, '%d send cases' % len(sent))
row(5, 'stored ledger', lines('plain_main', 'end') and refused('header_main', 'stored header digest'))
row(6, 'model and flags', refused('identity_main', "['config_sha256']") and refused('flags_main', "{'cudnn_deterministic': [True, False]}"))
waits = lambda n: len(lines(n, 'card refused'))
row(7, 'memory', lines('plain_main', 'card')[0]['free_mib'] == 14336 and refused('memory_main', 'no admission') and waits('memory_main') == 3 and refused('unread_main', 'no admission') and waits('unread_main') == 1
    and waits('wait_control') == 2 and lines('wait_control', 'end') and waits('clock_control') == 1 and lines('clock_control', 'end'))
passes = {p['variant']: p for n in ('plain_main', 'plain_control') for p in lines(n, 'pass')}
tested = lines('plain_main', 'windows')[0]['tested']
row(8, 'query order', len(passes) == 3 and all(p['order_checks'] == 12 * tested and p['order_not_unique'] == 0 for p in passes.values()) and refused('order_main', 'query order'), '%d windows' % tested)
kinds = {v: sorted(p['calls']) for v, p in passes.items()}
row(9, 'functions in use', kinds == {'original32': [], 'formula64': ['pair_value float64', 'pair_weight float64'], 'formula32': ['pair_value float32', 'pair_weight float32']}
    and 'attention functions used' in lines('nohook_control', 'error')[0]['reason'] and not lines('nohook_control', 'end'))
plain = verdict('plain_report')
row(10, 'F1', plain[:2] == ('+++++', True) and verdict('weights_report')[:3] == ('-++++', False, 'not readable'))
row(11, 'F3 F4', verdict('leak_report')[:3] == ('++--+', False, 'not readable') and verdict('residual_report')[:3] == ('++-++', False, 'not readable'))
row(12, 'control', plain[2:4] == ('supports precision', 11) and verdict('partial_report')[:4] == ('+++++', True, 'implementation not ruled out', 1)
    and verdict('kernel_report')[:4] == ('+++++', True, 'implementation not separated', 0))
again = verdict('oom_report')
result = lambda e: {k: v for k, v in e.items() if k != 'passes'}
row(13, 'attempts', refused('again_main', 'step already finished') and [d['attempt'] for d in lines('oom_control', 'error') + lines('oom_control', 'end')] == [1, 2]
    and [d['attempt'] for d in lines('oom_report', 'error') + lines('oom_report', 'end')] == [1, 2] and lines('oom_control', 'error')[0]['forwards'] == 39 and result(again[4]) == result(plain[4]))
leaks = [f.name for f in OUT.glob('*.txt') if f.name not in ('make.txt', 'launch.txt') and re.search(r'toy-window|toy\d+-|[0-9a-f]{24}\.npz', f.read_text(encoding='utf-8', errors='replace'))]
hidden = all(refused(n + '_main', 'text in the .err file') and re.search(w, (OUT / (n + '_main.err')).read_text(encoding='utf-8', errors='replace'))
             for n, w in (('lostinput', 'toy-window'), ('lostshard', r'[0-9a-f]{24}\.npz'), ('badshard', r'[0-9a-f]{24}\.npz')))
row(14, 'no window names', not leaks and hidden, ' '.join(leaks))
ok = sorted(seen) == list(range(1, ROWS + 1)) and all(seen.values())
print('ACCEPTANCE', 'PASS' if ok else 'FAIL', sum(seen.values()), 'of', ROWS)
sys.exit(not ok)
