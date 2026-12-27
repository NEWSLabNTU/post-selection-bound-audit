"""Runs the whole acceptance on this PC, three processes at a time, and stores every output in records/r3/.
Usage: drive32.py <new data folder>"""
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

data, here = Path(sys.argv[1]).resolve(), Path(__file__).resolve().parent
rec = here / 'records/r3'
rec.mkdir(parents=True)
data.mkdir(parents=True)
six, seven, eight = '20261006', '20261007', '20261008'
runs = {'s06': (six, 'good', 'raw'), 's07': (seven, 'good', 'raw'), 's08': (eight, 'good', 'raw'),
        's06_refused': (six, 'bad', 'raw'), 's07_refused': (seven, 'bad', 'raw'), 's08_refused': (eight, 'bad', 'raw'),
        'x06': (six, 'good', 'six'), 'x07': (seven, 'good', 'six'), 'x08': (eight, 'good', 'six')}
for f in ('paths_stream', 'paths_compute', 'bias_stream', 'bias_compute', 'big_D', 'other_donor', 'drop_outside'):
    runs['s06_' + f] = (six, 'good', 'raw', f)
runs['s06_write_once'] = (six, 'good', 'raw', 'F_statistics', 'F_projection', 'F_profile')
runs['s06_write_twice'] = (six, 'good', 'raw', 'F_projection', 'F_projection_2', 'F_profile', 'F_profile_2')
D = lambda *names: [str(data / x) for x in names]
first = {k: ['run_seed32.py', v[0], *D(k), '6', v[1], v[2], *v[3:]] for k, v in runs.items()}
first['refA'] = ['run_memory32.py', *D('refA'), '6', 'good', '6', 'good', '6', 'good']
first['refB'] = ['run_memory32.py', *D('refB'), '6', 'good', '6', 'bad', '6', 'good']
second = {'code': ['check_code32.py'],
          'jointA': ['run_joint32.py', *D('jointA', 's06', 's07', 's08', 'refA'), 'ppp'],
          'jointB': ['run_joint32.py', *D('jointB', 's06', 's07_refused', 's08', 'refB'), 'prp'],
          **{'ndpnet' + s: ['run_ndpnet32.py', *D('x' + s)] for s in ('06', '07', '08')},
          **{'reference' + s: ['run_reference32.py', *D('s' + s)] for s in ('06', '07', '08')},
          'refuse': ['run_refuse32.py', *D('refuse', '.')],
          'missing_absent': ['run_missing32.py', *D('missing_absent', '.'), 'absent'],
          'missing_changed': ['run_missing32.py', *D('missing_changed', '.'), 'changed'],
          'scale': ['run_scale32.py']}


def run(item):
    name, args = item
    t = time.time()
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(here / args[0]), *args[1:]], cwd=here, capture_output=True)
    (rec / (name + '.txt')).write_bytes(('command %s\n' % ' '.join(args)).encode() + r.stdout + r.stderr + b'\nexit %d\n' % r.returncode)
    last = [x for x in r.stdout.decode('utf-8', 'replace').splitlines() if x.startswith('checks=')]
    return '%-18s exit %d  %5.1f s  %s' % (name, r.returncode, time.time() - t, last[0] if last else '')


lines = [time.strftime('%Y-%m-%d %H:%M:%S start')]
print(lines[0], flush=True)
for group in (first, second):
    with ThreadPoolExecutor(3) as pool:
        for line in pool.map(run, group.items()):
            lines.append(line)
            print(line, flush=True)
lines.append(time.strftime('%Y-%m-%d %H:%M:%S end'))
(rec / 'SUMMARY.txt').write_text('\n'.join(lines) + '\n', 'utf-8', newline='\n')
print(lines[-1])
