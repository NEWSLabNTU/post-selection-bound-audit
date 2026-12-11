"""Evaluate one local rehearsal folder against the acceptance plan. Prints observed and expected per case.

Usage: python -B check_rehearsal.py <rehearsal folder> main|waiterfail
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
out, rnd = Path(sys.argv[1]), sys.argv[2]
ok = []


def check(name, observed, expected, good=None):
    good = (observed == expected) if good is None else good
    ok.append(good)
    print(f'{"PASS" if good else "FAIL"} {name}: observed {observed!r} expected {expected!r}')


def text(n):
    return (out / n).read_text(encoding='utf-8', errors='replace')


def js(n):
    lines = [x for x in text(n).splitlines() if x.startswith('{')]
    return json.loads(lines[-1]) if lines else None


def exit_of(n):
    return [x for x in text(n).splitlines() if x.startswith('EXIT ')][-1].split()[1]


if rnd == 'waiterfail':
    t = text('03_waiter_result.txt')
    check('waiter recorded NOT LAUNCHED with 06 exit 1', 'NOT LAUNCHED' in t and 'exit_code=1' in t, True)
    check('no 07 runtime directory', 'full_densetnt_20261007' in t.split('=== runtime listing')[1].split('===')[0], False)
    check('no 07 output', t.strip().endswith('no'), True)
else:
    A = js('02_solo_A.txt')
    l6 = A['ledgers']['20261006']
    check('solo A: 06 supervisor live, writer found', [l6.get('supervisor_live'), l6.get('writer_pid') is not None], [True, True])
    check('solo A: 07 absent', [A['ledgers']['20261007']['runtime_exists'], A['ledgers']['20261007']['output_exists']], [False, False])
    check('solo A: boundary observed, rows advanced', l6['boundary'] is not None and l6['boundary']['rows'] > l6['snapshot']['rows'], True)
    check('solo A: writer CPU measured', l6.get('cpu', {}).get('cores', 0) > 0, True)
    L = js('04_launch07.txt')
    check('launch07: identity', [L['seed'], L['command'][1].endswith('runtime/full_densetnt_20261007/supervise.sh'), L['gpu']],
          [20261007, True, 'GPU-d009f623-6933-aef3-659f-46d609b322b8'])
    C = js('05_both_C.txt')
    check('both C: boundaries for 06 and 07', [C['ledgers']['20261006']['boundary'] is not None, C['ledgers']['20261007']['boundary'] is not None], [True, True])
    check('both C: 07 writer found', C['ledgers']['20261007'].get('writer_pid') is not None, True)
    R = js('06_readback07.txt')
    check('readback 07 remote row checks', R['result'], 'PASS')
    pre = js('03_preflight.txt')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / 'src.json'
        src.write_text(json.dumps([dict(name='last.pt', sha256=pre['checkpoint_07']['sha256'])]))
        r = subprocess.run([sys.executable, '-B', str(HERE / 'check_readback.py'), str(out / '06_readback07.txt'), '20261007', str(src)],
                           capture_output=True, text=True)
    (out / '06b_check_readback_local.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
    fails = [x for x in r.stdout.splitlines() if x.startswith('FAIL')]
    check('check_readback on the stand-in: only the stand-in numpy row differs', [x.split(':')[0] for x in fails],
          ['FAIL numpy used by the readback'])
    t = text('07_launch07_again_mustfail.txt')
    check('launcher refuses an existing 07 output (must fail)', [exit_of('07_launch07_again_mustfail.txt') != '0', 'AssertionError' in t], [True, True])
    D = js('08_both_D.txt')
    check('both D: boundaries for 06 and 07', [D['ledgers']['20261006']['boundary'] is not None, D['ledgers']['20261007']['boundary'] is not None], [True, True])
    T = js('09_stop07_tampered_mustfail.txt')
    check('stop07 with the 06 identity refuses (must fail)', [T['result'], exit_of('09_stop07_tampered_mustfail.txt')], ['REFUSED: nothing signalled', '1'])
    check('launch.json restored byte-identical', 'restored' in text('09_stop07_tampered_mustfail.txt'), True)
    S = js('10_stop07.txt')
    check('stop07 stops and keeps', [S['result'], S['exit_code'], len(S['renamed'])], ['STOPPED AND KEPT', '143', 2])
    A2 = js('11_solo_after_stop.txt')
    check('06 untouched after the stop (same supervisor, live)', [A2['ledgers']['20261006']['supervisor_live'], A2['ledgers']['20261006']['launch']['pid']],
          [True, l6['launch']['pid']])
    check('07 paths free after the stop', [A2['ledgers']['20261007']['runtime_exists'], A2['ledgers']['20261007']['output_exists']], [False, False])
    dep = text('12_deploy_waiter.txt')
    check('waiter deploy: both digests OK, identity printed', [dep.count(': OK'), js('12_deploy_waiter.txt') is not None], [2, True])
    wf = text('13_waiter_files.txt')
    check('waiter saw 06 exit 0 + receipt and launched 07', ['exit_code=0 receipt=present' in wf, 'launcher exit 0' in wf], [True, True])
    r07 = wf.split('=== /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/full_densetnt_20261007/exit_code.txt')[1].split('===')[0].strip()
    check('relaunched 07 exit code', r07, '0')
    dec = json.JSONDecoder()
    blocks = {b.split('\n', 1)[0].strip(): b.split('\n', 1)[1] for b in wf.split('=== ')[1:]}
    rec06 = dec.raw_decode(blocks['/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006/receipt.json'].lstrip())[0]
    rec07 = dec.raw_decode(blocks['/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007/receipt.json'].lstrip())[0]
    check('relaunched 07 receipt: seed and at least 3,000 predictions', [rec07['seed'], rec07['predictions'] >= 3000], [20261007, True])
    Q = js('14_solo_quiescent.txt')
    full = text('14b_fullcount_06.txt').split('(')[1].split(')')[0].split(',')
    check('quiescent reading equals full count (rows, windows)', [Q['ledgers']['20261006']['snapshot']['rows'], Q['ledgers']['20261006']['snapshot']['windows']],
          [int(full[0]), int(full[1])])
    worst = [rec06['standin_worst_commit_seconds'], rec07['standin_worst_commit_seconds']]
    check('stand-in writers: longest commit wait < 1 s while readers ran (06, relaunched 07)', [round(x, 3) for x in worst], '< 1.0 each',
          good=len(worst) == 2 and max(worst) < 1.0)
    F = js('15_readback06_corrupt_mustfail.txt')
    check('readback flags a changed top_index (must fail)', [F['result'], any('top_index != argmax' in p for b in F['bad_rows_first_20'] for p in b['problems'])],
          ['FAIL', True])
    t = text('16_solo_incomplete_mustfail.txt')
    check('reader refuses an incomplete last window (must fail)', [exit_of('16_solo_incomplete_mustfail.txt') != '0', 'last committed window incomplete' in t], [True, True])
print('RESULT', 'PASS' if all(ok) else f'FAIL ({ok.count(False)} of {len(ok)})')
raise SystemExit(0 if all(ok) else 1)
