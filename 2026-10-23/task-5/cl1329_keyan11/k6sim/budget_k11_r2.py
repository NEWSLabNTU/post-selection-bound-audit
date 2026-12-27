"""Research 11, CL1329. Arithmetic on my stored 118 timing records. No server access.
r2 supersedes budget_k11.py, which stopped on a record that also holds a cut copy of the start
line; r2 skips lines that are not complete JSON. Formulas unchanged.
For each full-size synthetic record: G, stage and per-function totals, memory, and what the
registered budget formula ceil(I + 133.5 G) + 7200 gives with the I measured by a02 on 241.
Usage: python -B budget_k11_r2.py <T5 root> <241 K6 status log number> <output file (new)> <label=record.out> ...
"""
import json, math, sys
from pathlib import Path

root, lognum, dst = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
REC = root / 'cl1329_keyan11/k6sim/records'
status = json.loads(next(l for l in (root / (LOG % lognum)).read_text('utf-8').splitlines() if l.startswith('{"absent"')))
I = status['cache']['init_seconds']
out = ['I measured by a02 on 241 (three banks, log #%d): %.9f s' % (lognum, I)]
for hours in (48, 64):
    out.append('largest G under %d h: %.2f s' % (hours, (hours * 3600 - 7200 - I) / 133.5))
out.append('mainline scheduling bound quoted in the review: 1479 s')
tables = {}
for item in sys.argv[4:]:
    label, name = item.split('=')
    rows = []
    for l in (REC / name).read_text('utf-8').splitlines():
        if l.startswith('{'):
            try:
                rows.append(json.loads(l))
            except ValueError:
                pass
    cache = next(r for r in rows if r.get('event') == 'cache')
    group = next(r for r in rows if r.get('event') == 'group')
    memory = next(r for r in rows if r.get('event') == 'memory')
    end = next(r for r in rows if r.get('event') == 'end')
    inside = {}
    for r in rows:
        if r.get('event') == 'stage':
            for k, (n, s) in r['inside'].items():
                c = inside.setdefault(k, [0, 0.0])
                c[0] += n
                c[1] += s
    G = group['G_seconds']
    total = math.ceil(I + 133.5 * G) + 7200
    out.append('')
    out.append('== %s (%s)' % (label, name))
    out.append('one-seed cache build %.2f s, bank %d B' % (cache['seconds'], cache['bank_bytes']))
    out.append('G %.2f s (CPU %.2f s), complete %s, wall %.2f s, load at end %s' % (
        G, group['G_cpu_seconds'], end['complete'], end['wall_seconds'], '/'.join(end['loadavg'])))
    out.append('stages: ' + ', '.join('%s %.2f' % (k, v) for k, v in sorted(group['by_stage'].items(), key=lambda kv: -kv[1])))
    out.append('nested: ' + ', '.join('%s %.2f' % (k, v) for k, v in sorted(group['nested_total'].items(), key=lambda kv: -kv[1])))
    out.append('slowest stage %s, slowest nested %s' % (group['slowest_stage'], group['slowest_nested']))
    out.append('functions: ' + ', '.join('%s %.2f (%d)' % (k, s, n) for k, (n, s) in sorted(inside.items(), key=lambda kv: -kv[1][1]) if s >= 1))
    out.append('peak anonymous+bank %.2f GB with one bank; three banks by arithmetic %.2f GB; ru_maxrss %.2f GB' % (
        memory['peak_anon_plus_bank'] / 1e9, memory['three_bank_equivalent'] / 1e9, memory['ru_maxrss_bytes'] / 1e9))
    out.append('budget formula with this G: %d s = %.2f h; minus 48 h %+d s; minus 64 h %+d s' % (
        total, total / 3600, total - 172800, total - 230400))
    out.append('G minus limits: 48 h %+.2f s, schedule 1479 %+.2f s, 64 h %+.2f s' % (
        G - (172800 - 7200 - I) / 133.5, G - 1479, G - (230400 - 7200 - I) / 133.5))
    tables[label] = (G, group, inside)
labels = list(tables)
for a, b in zip(labels, labels[1:]):
    (ga, gra, ia), (gb, grb, ib) = tables[a], tables[b]
    out.append('')
    out.append('== %s to %s: G %+.2f s (%.1f %%)' % (a, b, gb - ga, 100 * (gb - ga) / ga))
    out.append('nested: ' + ', '.join('%s %+.2f' % (k, grb['nested_total'][k] - gra['nested_total'][k]) for k in gra['nested_total']))
    out.append('functions: ' + ', '.join('%s %+.2f' % (k, ib.get(k, [0, 0.0])[1] - ia[k][1]) for k in ia if abs(ib.get(k, [0, 0.0])[1] - ia[k][1]) >= 1))
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
