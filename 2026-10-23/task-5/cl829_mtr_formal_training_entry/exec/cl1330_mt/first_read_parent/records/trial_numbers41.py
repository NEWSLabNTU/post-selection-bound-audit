"""Numbers of the full-size trial a03 on 241 and of the two O_CERT runs on 139, taken from the stored looks. Reads only.
Usage: trial_numbers41.py"""
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
L = R.parents[1] / 'link08prod'
text = (R / 's15_look_both_3.txt').read_text('utf-8').split('== a03')[1].split('== others')[0]
start = [json.loads(x) for x in (R / 's13_look_a03_2.txt').read_text('utf-8').splitlines() if x.startswith('{"at"') and '"started"' in x]
at = lambda x: datetime.strptime(x, '%Y-%m-%dT%H:%M:%S%z')
t0 = min(at(x['at']) for x in start)
ends = {k: json.loads(v) for k, v in re.findall(r'EXIT_(\w+)\.json\n(\{.*\})', text)}
t1 = at(ends['joint_01']['at'])
print('a03 first step started', t0.isoformat(), 'joint step ended', t1.isoformat(), 'total %d s = %d h %02d min' % ((t1 - t0).total_seconds(), *divmod(round((t1 - t0).total_seconds() / 60), 60)))
print('a03 exit codes', sorted((k, x['rc']) for k, x in ends.items()))
for k in sorted(ends):
    print('a03', k, 'seconds %.0f' % ends[k]['seconds'], 'peak_mb', ends[k]['peak_mb'])
pre = [x for k, x in ends.items() if k.startswith('prelabel')]
print('a03 largest peak of one process %d MB; three label-free passes at once %d MB' % (max(x['peak_mb'] for x in ends.values()), sum(x['peak_mb'] for x in pre)))
far = [json.loads(x) for x in text.splitlines() if x.startswith('{"apart_mm"')]
print('a03 seeds measured', len(far), 'largest distance of the two fits: values %.1e mm, thresholds %.1e mm' % (max(v for x in far for v in x['apart_mm'].values()), max(x['thresholds_mm'] for x in far)))
small = re.findall(r'^(\w+) rc (\d+) (?:checks=(\d+) )?failed=(\d+)', (R / 's13_look_a03_2.txt').read_text('utf-8') + '\n' + (R / 's15_look_both_2.txt').read_text('utf-8').split('== a03')[1], re.M)
small = {k: (int(rc), int(n or 0), int(bad)) for k, rc, n, bad in small}
direct = small.pop('direct')
print('a03 on 60 windows: situations', len(small), 'with a failure', sum(1 for x in small.values() if x[0] or x[2]), sorted(small))
print('a03 on 60 windows: comparison with the other way, exit', direct[0], 'failed', direct[2])
j = json.loads(re.search(r'JOINT_step_01\.json\n(\{.{40})', text)[1].split(',')[0] + '}')
print('a03 joint acceptance', j['acceptance'])


def cpu(name, part=None):
    t = (R / name).read_text('utf-8')
    t = t.split(part)[1] if part else t
    m = re.search(r'^\s*2099191\s+(\d+)\s+(\d+)', t, re.M)
    return int(m[1]), int(m[2])


a, b, c, d = cpu('s09_look_a02_1.txt'), cpu('s13_look_a03_1.txt', '== others before'), cpu('s15_look_both_3.txt', '== a03'), cpu('s15_look_both_3.txt', '== others')
share = lambda x, y: 100 * (y[1] - x[1]) / (y[0] - x[0])
print('S5 process 2099191, share of one CPU: before my trials %.0f%%, during a03 %.0f%%, after it %.0f%%' % (share((0, 0), a), share(b, c), share(c, d)))
CN = timezone(timedelta(hours=8))
hm = lambda ns: datetime.fromtimestamp(ns / 1e9, CN).strftime('%Y-%m-%d %H:%M:%S')
for s in ('07', '08'):
    x, = [x for x in (L / ('ordercert%s_collect%s_c3.out' % (s, s))).read_text('utf-8').splitlines() if x.startswith('certificate CLOSED ')]
    x = json.loads(x.split(' ', 3)[3])
    p, v = x['stages']
    r = json.loads((L / ('receive_cert%s_c3.txt' % s)).read_text('utf-8'))
    print('O_CERT', s, 'state', r['state'], 'exit', r['exit'], 'windows', x['totals']['windows'], 'actions', x['totals']['actions'], '| host clock', hm(p['start']), 'to', hm(v['end']),
          '| computed %d s, checked %d s' % ((p['end'] - p['start']) / 1e9, (v['end'] - v['start']) / 1e9), '| 32 windows', r['matched_32']['peak_mm'], 'flips', r['matched_32']['six_order'], r['matched_32']['six_set'], r['matched_32']['top1'])
