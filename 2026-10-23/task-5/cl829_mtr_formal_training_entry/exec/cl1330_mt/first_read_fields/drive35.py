"""Runs the whole acceptance on this PC, six processes at a time, one thread each; the scale test alone, and stores every output in records/r6/.
Usage: drive35.py <new data folder>"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ONE = dict(os.environ, **{k + '_NUM_THREADS': '1' for k in ('OMP', 'OPENBLAS', 'MKL')})
WORKERS = int(os.environ.get('WORKERS', 6))
data, here = Path(sys.argv[1]).resolve(), Path(__file__).resolve().parent
rec = here / 'records/r6'
rec.mkdir(parents=True)
data.mkdir(parents=True)
six, seven, eight = '20261006', '20261007', '20261008'
runs = {'s06': (six, 'good', 'raw'), 's07': (seven, 'good', 'raw'), 's08': (eight, 'good', 'raw'),
        's06_refused': (six, 'bad', 'raw'), 's07_refused': (seven, 'bad', 'raw'), 's08_refused': (eight, 'bad', 'raw'),
        'x06': (six, 'good', 'six'), 'x07': (seven, 'good', 'six'), 'x08': (eight, 'good', 'six')}
for f in ('paths_stream', 'paths_compute', 'bias_stream', 'bias_compute', 'big_D', 'small_D', 'big_D_top1', 'other_donor',
          'drop_outside', 'paths_call', 'donor_digest', 'bias_call', 'cert_stream', 'cert_call', 'C_breaks', 'ends_stream',
          'ends_compute', 'ends_call', 'FDE_column'):
    runs['s06_' + f] = (six, 'good', 'raw', f)
runs['s06_write_once'] = (six, 'good', 'raw', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')
runs['s06_write_twice'] = (six, 'good', 'raw', 'F_projection', 'F_projection_2', 'F_profile', 'F_profile_2',
                           'F_endpoint', 'F_endpoint_2', 'C_profile', 'C_profile_2')
D = lambda *names: [str(data / x) for x in names]
first = {k: ['run_seed35.py', v[0], *D(k), '6', v[1], v[2], *v[3:]] for k, v in runs.items()}
first['refA'] = ['run_memory35.py', *D('refA'), '6', 'good', '6', 'good', '6', 'good']
first['refB'] = ['run_memory35.py', *D('refB'), '6', 'good', '6', 'bad', '6', 'good']
second = {'code': ['check_code35.py'],
          'jointA': ['run_joint35.py', *D('jointA', 's06', 's07', 's08', 'refA'), 'ppp'],
          'jointB': ['run_joint35.py', *D('jointB', 's06', 's07_refused', 's08', 'refB'), 'prp'],
          **{'ndpnet' + s: ['run_ndpnet35.py', *D('x' + s)] for s in ('06', '07', '08')},
          **{'reference' + s: ['run_reference35.py', *D('s' + s)] for s in ('06', '07', '08')},
          **{'records' + s: ['run_records35.py', *D('s' + s, 'records' + s)] for s in ('06', '07', '08')},
          'records_refused': ['check_records34.py', *D('s07_refused')], 'records_column': ['check_records34.py', *D('s06_FDE_column')],
          'refuse': ['run_refuse35.py', *D('refuse', '.')],
          'missing_absent': ['run_missing35.py', *D('missing_absent', '.'), 'absent'],
          'missing_changed': ['run_missing35.py', *D('missing_changed', '.'), 'changed']}


def run(item):
    name, args = item
    t = time.time()
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(here / args[0]), *args[1:]], cwd=here, capture_output=True, env=ONE)
    (rec / (name + '.txt')).write_bytes(('command %s\n' % ' '.join(args)).encode() + r.stdout + r.stderr + b'\nexit %d\n' % r.returncode)
    last = [x for x in r.stdout.decode('utf-8', 'replace').splitlines() if x.startswith('checks=')]
    want = 1 if name == 'records_column' else 0
    return ('  ' if r.returncode == want else '!!') + ' %-18s exit %d  %5.1f s  %s' % (name, r.returncode, time.time() - t, last[0] if last else '')


third = {'endpointA': ['run_endpoint35.py', *D('jointA/aggregate', 's06', 's07', 's08')],
         'endpointB': ['run_endpoint35.py', *D('jointB/aggregate', 's06', 's07_refused', 's08')]}
lines = [time.strftime('%Y-%m-%d %H:%M:%S start')]
print(lines[0], flush=True)
for group in (first, second, third, {'scale': ['run_scale35.py']}):
    with ThreadPoolExecutor(WORKERS) as pool:
        for line in pool.map(run, group.items()):
            lines.append(line)
            print(line, flush=True)
lines.append(time.strftime('%Y-%m-%d %H:%M:%S end'))
(rec / 'SUMMARY.txt').write_text('\n'.join(lines) + '\n', 'utf-8', newline='\n')
print(lines[-1])
