"""CL1147 N-4 and N-3: the closing summary. Usage: python -B summary.py <job folder>   (read-only; prints)
One line per item from results/; an item without a file is NOT_RUN. Then the readings, the sizes written, and every file of the
read-only folders whose change time is later than STARTED (expected: none). Exit 0 all three items DONE and no such file; 1 otherwise."""
import json, os, sys
from pathlib import Path

J = Path(sys.argv[1]); ok = True
ROOTS = ('/home/thsxw/dense_n1zero118_20261213', '/home/thsxw/dense_x118_20261211', '/home/thsxw/dense_s0pre118_20261213', '/home/thsxw/ndpnet_womd_prep_20261202',
         '/home/thsxw/ndpnet_densetnt_dense_linux_20261202', '/home/thsxw/ndp_hours118_20261211', '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203')
roots = os.environ.get('ABD_ROOTS', '').split(';') if os.environ.get('ABD_ROOTS') else ROOTS  # the test on the PC names its own folders
for k in 'ABD':
    f = J / f'results/{k}.txt'; line = f.read_text().strip() if f.exists() else f'ITEM {k} NOT_RUN rc=none no result file'
    ok &= line.startswith(f'ITEM {k} DONE rc=0'); print(line)
for s in (20261006, 20261007, 20261008):
    f = J / f'checks/a_{s}.json'
    if f.exists():
        d = json.loads(f.read_text()); print('A', s, 'exit', d['exit'], 'case', d.get('case'), json.dumps(d.get('reading')))
for n in ('a_smoke', 'b'):
    f = J / f'checks/{n}.json'
    if f.exists():
        d = json.loads(f.read_text()); print(n, 'exit', d['exit'], 'windows', d['windows'], 'V', json.dumps(d['V']), 'R', json.dumps(d['R']))
f = J / 'checks/d.json'
if f.exists():
    print('D', f.read_text().replace('\n', ' '))
for n in ('a_smoke', 'd_smoke'):
    f = J / f'checks/{n}_opened.json'
    if f.exists():
        d = json.loads(f.read_text()); print('AUDIT', n, 'writes outside', d['writes_outside'], 'reads outside', d['reads_outside'], 'data files read', json.dumps(d['data_files_read']))
t = (J / 'STARTED').stat().st_mtime; late = []
for r in roots:
    for d, _, files in os.walk(r):
        for x in files:
            p = os.path.join(d, x)
            if os.lstat(p).st_ctime > t:
                late.append(p)
print('FILES_CHANGED_IN_READ_ONLY_FOLDERS_SINCE_START', len(late), late[:20]); ok &= not late
print('BYTES_WRITTEN', sum(p.stat().st_size for p in J.rglob('*') if p.is_file()))
print('SUMMARY', 'ALL_DONE' if ok else 'NOT_ALL_DONE'); sys.exit(0 if ok else 1)
