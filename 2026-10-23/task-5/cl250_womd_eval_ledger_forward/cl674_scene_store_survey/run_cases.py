"""CL674 acceptance cases: run the checks on the real inputs (must pass) and on the must-fail copies, and judge each expectation.
usage: python -I -B run_cases.py v <server output> <expected json> <cases folder> <label> <records folder>
       python -I -B run_cases.py q <report md> <quotes manifest> <cases folder> <label> <records folder>
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
mode, first, second, folder, label, records = (sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]),
                                               pathlib.Path(sys.argv[4]), sys.argv[5], pathlib.Path(sys.argv[6]))
summary = records/('run_cases_%s_%s.txt' % (mode, label))
if summary.exists():
    print('STOP: output exists')
    sys.exit(2)
cases = json.loads((folder/'CASES.json').read_text(encoding='utf-8'))
lines, verdicts = [], []


def emit(text):
    lines.append(text)
    print(text)


def run(script, args, name):
    out = records/('case_%s_%s_%s.txt' % (mode, label, name))
    rc = subprocess.run([sys.executable, '-I', '-B', str(HERE/script)] + args + ['--out', str(out)],
                        capture_output=True, text=True, encoding='utf-8').returncode
    emit('case %s: rc %d, output %s' % (name, rc, out))
    return out.read_text(encoding='utf-8')


def expect(name, observed, expected):
    ok = observed == expected
    verdicts.append(ok)
    emit('EXPECT %s | observed %s | expected %s | %s' % (name, observed, expected, 'MET' if ok else 'NOT MET'))


if mode == 'v':
    def result(text):
        return json.JSONDecoder().raw_decode(text)[0]
    real = result(run('check_v.py', ['--server', str(first), '--expected', str(second)], 'real'))
    m1 = result(run('check_v.py', ['--server', str(first), '--expected', str(folder/'m_v1_expected.json')], 'm_v1'))
    m2 = result(run('check_v.py', ['--server', str(first), '--expected', str(folder/'m_v2_expected.json')], 'm_v2'))
    m5 = result(run('check_v.py', ['--server', str(folder/'m_v5_server.txt'), '--expected', str(second)], 'm_v5'))
    props = ('V1', 'V2', 'V5', 'U1', 'U2')
    expect('real: V1 V2 V5 U1 U2', {p: real[p] for p in props}, {p: True for p in props})
    expect('m_v1: V1', m1['V1'], False)
    expect('m_v1: rows not found', [t['shard'] for t in m1['V1_table'] if t['observed_kind'] != 'dir'], [cases['m_v1']['shard']])
    expect('m_v2: V2', m2['V2'], False)
    expect('m_v5: V5', m5['V5'], False)
    expect('m_v5: df line count', next(c['observed'] for c in m5['checks'] if c['name'] == 'df lines between markers'), 1)
elif mode == 'q':
    real = run('check_quotes.py', ['--manifest', str(second), '--report', str(first)], 'real')
    mq = run('check_quotes.py', ['--manifest', str(second), '--report', str(folder/'m_quote_report.md')], 'm_quote')
    expect('real: failing quotes', real.splitlines()[-4], "quotes checked 37; failing []")
    expect('m_quote: failing quotes', mq.splitlines()[-4], "quotes checked 37; failing ['q04']")
emit('ALL EXPECTATIONS MET: %s (%d)' % (all(verdicts), len(verdicts)))
summary.write_text('\n'.join(lines) + '\n', encoding='utf-8')
