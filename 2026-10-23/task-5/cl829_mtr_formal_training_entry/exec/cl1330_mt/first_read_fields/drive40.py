"""Runs what supplements 05 and 06 and the last two reviews touched, on this PC, one thread each, and stores every output in records/r10/:
three seeds from start to end, every seed with a fault, the joint step, the records, the refusals, the endpoint aggregates,
the acts.
Not run again, because no line behind them changed: comparison with NDPNet's program and with the reference program, time and
memory, the original programs' own route (its output is taken from the data folder of version 38). See records/r8/.
Usage: drive40.py <new data folder> <data folder of version 38> [another folder for the outputs]"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

T5 = Path(__file__).resolve().parents[4]
REG = os.pathsep.join(str(T5 / x) for x in ('cl1329_keyan11/da29/r2/collect_01', 'cl1329_keyan11/da29/r2', 'cl1321_keyan10/candidate/t1',
      'cl1320_keyan10/supplement', 'cl1323_keyan10', 'cl1324_keyan10', 'cl1324_keyan10/dense'))          # fit29, then the parent's own modules
ONE = dict(os.environ, PYTHONPATH=REG, **{k + '_NUM_THREADS': '1' for k in ('OMP', 'OPENBLAS', 'MKL')})
WORKERS = int(os.environ.get('WORKERS', 6))
data, here = Path(sys.argv[1]).resolve(), Path(__file__).resolve().parent
before = Path(sys.argv[2]).resolve()
rec = here / (sys.argv[3] if len(sys.argv) > 3 else 'records/r10')
rec.mkdir(parents=True)
data.mkdir(parents=True)
six, seven, eight = '20261006', '20261007', '20261008'
runs = {'s06': (six, 'good', 'raw'), 's07': (seven, 'good', 'raw'), 's08': (eight, 'good', 'raw'),
        's06_refused': (six, 'bad', 'raw'), 's07_refused': (seven, 'bad', 'raw'), 's08_refused': (eight, 'bad', 'raw')}
for f in ('paths_stream', 'paths_compute', 'bias_stream', 'bias_compute', 'big_D', 'small_D', 'big_D_top1', 'other_donor',
          'drop_outside', 'paths_call', 'donor_digest', 'bias_call', 'cert_stream', 'cert_call', 'C_breaks', 'ends_stream',
          'ends_compute', 'ends_call', 'no_status', 'FDE_column', 'acted_call', 'no_share'):
    runs['s06_' + f] = (six, 'good', 'raw', f)
runs['s06_write_once'] = (six, 'good', 'raw', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')
runs['s06_acted_write'] = (six, 'good', 'raw', 'F_acted', 'F_acted_2')
runs['s06_write_twice'] = (six, 'good', 'raw', 'F_projection', 'F_projection_2', 'F_profile', 'F_profile_2',
                           'F_endpoint', 'F_endpoint_2', 'C_profile', 'C_profile_2')
runs['s06_write_none'] = (six, 'good', 'raw', *[a + q for a in ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint',
                                                                 'C_product', 'C_profile') for q in ('', '_2')])
for f in ('top1', 'flat', 'six', 'still', 'menus', 'no_C'):
    runs['s06_' + f] = (six, 'good', 'raw', f)
for f in ('paths_compute', 'bias_compute', 'ends_compute', 'cert_call'):
    runs['s06_%s_unwritten' % f] = (six, 'good', 'raw', f, 'finish_fails')
runs = {'many06': (six, 'good', 'raw'), **runs}                       # 170 windows
D = lambda *names: [str(data / x) for x in names]
first = {k: ['run_seed40.py', v[0], *D(k), '6', v[1], v[2], *v[3:]] for k, v in runs.items()}
second = {'code': ['check_code40.py'],
          'jointA': ['run_joint40.py', *D('jointA', 's06', 's07', 's08'), str(before / 'refA'), 'ppp'],
          'jointB': ['run_joint40.py', *D('jointB', 's06', 's07_refused', 's08'), str(before / 'refB'), 'prp'],
          **{'records' + s: ['run_records40.py', *D('s' + s, 'records' + s)] for s in ('06', '07', '08', '07_refused')},
          'records_refused': ['check_records40.py', *D('s07_refused')], 'records_column': ['check_records40.py', *D('s06_FDE_column')],
          'records_no_C': ['check_records40.py', *D('s06_no_C')],
          'many_records': ['check_records40.py', *D('many06')],
          **{'acted%s_%s' % (s, q): ['run_acted40.py', *D('s' + s, 'acted%s_%s' % (s, q)), q] for s in ('06', '07', '08') for q in ('fit', 'S', 'N6')},
          'refuse': ['run_refuse40.py', *D('refuse', '.')],
          'missing_absent': ['run_missing40.py', *D('missing_absent', '.'), 'absent', str(before / 'refA')],
          'missing_changed': ['run_missing40.py', *D('missing_changed', '.'), 'changed', str(before / 'refA')]}


def run(item):
    name, args = item
    t = time.time()
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(here / args[0]), *args[1:]], cwd=here, capture_output=True, env=dict(ONE, WINDOWS='170') if 'many' in name else ONE)
    (rec / (name + '.txt')).write_bytes(('command %s\n' % ' '.join(args)).encode() + r.stdout + r.stderr + b'\nexit %d\n' % r.returncode)
    last = [x for x in r.stdout.decode('utf-8', 'replace').splitlines() if x.startswith('checks=')]
    want = {'records_column': 1, 'records_no_C': 3, 'extra_wrong': 1, 'extra_late': 1, 'extraA': 2, 'extraB': 2, 'extra_late2': 2}.get(name, 0)
    return ('  ' if r.returncode == want else '!!') + ' %-18s exit %d  %5.1f s  %s' % (name, r.returncode, time.time() - t, last[0] if last else '')


state = lambda name, done='receipts.json', *more: [str(data / name / done), ','.join([str(data / name), *more])]
A = state('s06') + state('s07') + state('s08')
late, rest = str(data / 's06_paths_stream/later'), state('s07') + state('s08')
third = {'extraA': ['check_extra40.py', *D('jointA/aggregate'), *A],
         'extraB': ['check_extra40.py', *D('jointB/aggregate'), *state('s06'), *state('s07_refused'), *state('s08')],
         'extra_wrong': ['check_extra40.py', *D('jointB/aggregate'), *A],
         'extra_late': ['check_extra40.py', *D('refuse/1 finished paths_stream'), *state('s06_paths_stream'), *rest],
         'extra_late2': ['check_extra40.py', *D('refuse/1 finished paths_stream'), *state('s06_paths_stream', 'finished.json', late), *rest],
         **{'finish_' + k: ['run_finish40.py', k, *D('finish_' + k, '.'), '8'] for k in ('streams', 'nowrite', 'refused', 'refused_nowrite', 'Cbroken', 'nocert', 'late', 'oncefail')},
         'endpointA': ['run_endpoint40.py', *D('jointA/aggregate', 's06', 's07', 's08')],
         'endpointB': ['run_endpoint40.py', *D('jointB/aggregate', 's06', 's07_refused', 's08')]}
lines = [time.strftime('%Y-%m-%d %H:%M:%S start')]
print(lines[0], flush=True)
for group in (first, second, third):
    with ThreadPoolExecutor(WORKERS) as pool:
        for line in pool.map(run, group.items()):
            lines.append(line)
            print(line, flush=True)
lines.append(time.strftime('%Y-%m-%d %H:%M:%S end'))
(rec / 'SUMMARY.txt').write_text('\n'.join(lines) + '\n', 'utf-8', newline='\n')
print(lines[-1])
