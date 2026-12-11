"""CL667 acceptance cases: run cl667_checks.py on the real saved output (must pass) and on the three mutated copies (must fail
as planned), then judge each expectation and record observed against expected.
usage: python -I -B run_cases.py <saved s01 output> <mutations folder made by make_mutations.py> <label> <records folder>
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
real, mfolder, label, records = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3], pathlib.Path(sys.argv[4])
summary_path = records/('run_cases_%s.txt' % label)
if summary_path.exists():
    print('STOP: output exists; choose a new label')
    sys.exit(2)
manifest = json.loads((mfolder/'MUTATIONS.json').read_text(encoding='utf-8'))
cases = dict(real=real, **{name: pathlib.Path(item['path']) for name, item in manifest.items()})
results, lines, verdicts = {}, [], []


def emit(text):
    lines.append(text)
    print(text)


for name, path in cases.items():
    out = records/('case_%s_%s.txt' % (label, name))
    rc = subprocess.run([sys.executable, '-I', '-B', str(HERE/'cl667_checks.py'), '--input', str(path), '--out', str(out)],
                        capture_output=True, text=True, encoding='utf-8').returncode
    results[name] = json.JSONDecoder().raw_decode(out.read_text(encoding='utf-8'))[0]
    emit('case %s: input %s, checks rc %d, output %s' % (name, path, rc, out))


def expect(name, observed, expected):
    ok = observed == expected
    verdicts.append(ok)
    emit('EXPECT %s | observed %s | expected %s | %s' % (name, observed, expected, 'MET' if ok else 'NOT MET'))


props = ('W1', 'W2', 'W3', 'U1', 'U2', 'U3')
expect('real: W1 W2 W3 U1 U2 U3', {p: results['real'][p] for p in props}, {p: True for p in props})
expect('m1_delete_row: W1', results['m1_delete_row']['W1'], False)
expect('m2_n_plus_1: W2', results['m2_n_plus_1']['W2'], False)
expect('m2_n_plus_1: W2 mismatch rows', results['m2_n_plus_1']['W2_mismatch_rows'], [manifest['m2_n_plus_1']['row']])
expect('m3_n_gt63_to_0: W3', results['m3_n_gt63_to_0']['W3'], False)
for group in ('kept', 'all'):
    expect('m3_n_gt63_to_0: %s K=63 N>K' % group, results['m3_n_gt63_to_0']['W3_table'][group]['K']['63']['N_gt_K'],
           results['real']['W3_table'][group]['K']['63']['N_gt_K'] - 1)
emit('ALL EXPECTATIONS MET: %s (%d)' % (all(verdicts), len(verdicts)))
summary_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
