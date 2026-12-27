"""Row 27 of plan r10: three made-up seeds of 5,858 windows, two at a time, then one joint step and its acceptance; and one seed whose
menus are as large as the real ones. run_big40.py says what is made up..
Usage: drive_big40.py <new data folder> <data folder of drive40.py> <folder for the outputs> [windows]"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

here = Path(__file__).resolve().parent
T5 = here.parents[3]
data, runs, rec, n = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else '5858'
data.mkdir()
REG = os.pathsep.join(str(T5 / x) for x in ('cl1329_keyan11/da29/r2/collect_01', 'cl1329_keyan11/da29/r2', 'cl1321_keyan10/candidate/t1',
                                            'cl1320_keyan10/supplement', 'cl1323_keyan10', 'cl1324_keyan10', 'cl1324_keyan10/dense'))
ENV = dict(os.environ, PYTHONPATH=REG, **{k + '_NUM_THREADS': '1' for k in ('OMP', 'OPENBLAS', 'MKL')})


def run(item):
    name, args, want = item
    t = time.time()
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(here / args[0]), *map(str, args[1:])], cwd=here, capture_output=True, env=ENV, stdin=subprocess.DEVNULL)
    (rec / (name + '.txt')).write_bytes(('command %s\n' % ' '.join(map(str, args))).encode() + r.stdout + r.stderr + b'\nexit %d\n' % r.returncode)
    line = ('  ' if r.returncode in want else '!!') + ' %-18s exit %d  %5.1f s' % (name, r.returncode, time.time() - t)
    print(line, flush=True)
    return line


s = {k: data / k for k in ('s06', 's07', 's08')}
lines = [time.strftime('%Y-%m-%d %H:%M:%S start')]
with ThreadPoolExecutor(2) as pool:                              # each needs more than 1 GB
    lines += pool.map(run, [('big' + k[1:], ['run_big40.py', 'seed', f, '202610' + k[1:], n, runs / k, 'few'], (0,)) for k, f in s.items()]
                      + [('big_menus', ['run_big40.py', 'seed', data / 'menus', '20261006', '300', runs / 's06', 'real'], (0,))])
lines.append(run(('big_joint', ['run_big40.py', 'joint', data / 'joint', *s.values()], (0,))))
state = [x for f in s.values() for x in (f / 'receipts.json', '%s,%s' % (f, f / 'later'))]
lines.append(run(('big_extra', ['check_extra40.py', data / 'joint/aggregate', *state], (0, 2))))             # both: complete; 2: small cells held back
lines.append(time.strftime('%Y-%m-%d %H:%M:%S end'))
(rec / 'SUMMARY_BIG.txt').write_text('\n'.join(lines) + '\n', 'utf-8', newline='\n')
