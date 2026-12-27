"""PC. Extra check W5b on one root. usage: accept_w5b.py PUMP.json. Expectations written before the first run, after w5_h5 and w5_load were read."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump
P = pump.Pump(sys.argv[1])
code = (HERE / 'w5b_side.py').read_bytes().hex()
code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
ask = lambda h: P.ask(h, "P=$(xxd -r -p <<'E'\n%s\nE\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s 2>&1 | tail -n 15\n" % (code, P.c['python'][h], P.c['root'][h]), 'w5b', 120)
with ThreadPoolExecutor(2) as pool:
    R = dict(zip(('142', '241'), pool.map(ask, ('142', '241'))))
bad = []


def row(name, seen, want):
    print('PASS' if seen == want else 'FAIL', name, '| observed', json.dumps(seen)[:300], '| expected', json.dumps(want)[:200])
    if seen != want:
        bad.append(name)


S = ('s20261006', 's20261007', 's20261008')
want = {'142': {'receive_history': False, **{s: True for s in S}, **{'send_' + s: False for s in S}},
        '241': {'send_history': False, **{'receive_' + s: False for s in S}}}
for h, r in R.items():
    row(h + ' phases and whether h5py was loaded', {k: v['h5py'] for k, v in r['phases'].items()}, want[h])
    for k, v in sorted(r['phases'].items()):
        row('%s %s A: hits that are not library program text (of %d hits, %d paths)' % (h, k, v['hits'], v['paths']), v['not_library_text'], [])
        row('%s %s B: list or h5 files opened' % (h, k), v['lists_or_h5'], [])
    row(h + ' must fail: made-up paths stay refused by A and B', r['made_up_kept_by_A'] + r['made_up_kept_by_B'], [True] * 11)
r = R['142']
row('142 dataset source is the one read', r['base_dataset_sha256'][:8], 'c190bd89')
row('142 both h5py.File lines sit in the two dataset methods', [r['h5py_File_lines'], r['h5py_File_in_the_two_methods']], [2, [1, 1]])
row('142 building the dataset always opens a list first', [r['init_calls_load_data'], r['get_data_list_opens_pkl'], r['load_data_branches']], [True, True, [2, 1]])
row('142 bound code never names a dataset or h5py', r['bound_code_builds_dataset'], [])
print('RESULT', 'PASS' if not bad else 'FAIL ' + '; '.join(bad))
sys.exit(bool(bad))
