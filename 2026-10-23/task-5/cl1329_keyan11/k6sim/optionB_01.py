"""Research 11, CL1329. Arithmetic for option B of supplement 01 (frozen bytes untouched, tree A).
Reads stored records: the tree A and tree B full-size timing records from 118 (synthetic data, one
process, one thread) and the closed K6 a02 status record from 241. No server access, no study file.
Everything printed after "scenario" is arithmetic on a 118 synthetic G, not a measurement on 241.
Usage: python -B optionB_01.py <T5 root> <tree A record> <tree B record> <241 K6 status log number> <output file (new)>
"""
import json, math, sys
from pathlib import Path

T5, rec_a, rec_b, k6, dst = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
LOG = 'cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt'
TAIL, RAM_241 = 7200, 131258000 * 1024


def events(path):
    ev = {}
    for l in path.read_text('utf-8').splitlines():
        if l.startswith('{'):
            j = json.loads(l)
            if j.get('event') in ('group', 'memory', 'end'):
                ev[j['event']] = j
    return ev


def cells(path, name):
    return next(l for l in path.read_text('utf-8').splitlines() if l.startswith(name + ' cells')).split()[3]


r = json.loads(next(l for l in (T5 / (LOG % k6)).read_text('utf-8').splitlines() if l.startswith('{"absent"')))
I, G241 = r['decision']['init_seconds'], r['decision']['group_seconds']
out = ['I measured by a02 on 241 (record #%d): %.9f s; a02 G on 241 (original tree, real data): %.9f s' % (k6, I, G241)]
for hours in (48, 64):
    out.append('largest G under %d h: %.2f s' % (hours, (hours * 3600 - TAIL - I) / 133.5))
res = {}
for name, tag, rec in (('tree A', 'A_full_01', rec_a), ('tree B', 'B_full_02', rec_b)):
    e = events(rec)
    g, mem, end = e['group'], e['memory'], e['end']
    G = g['G_seconds']
    quote = math.ceil(I + 133.5 * G) + TAIL
    res[name] = (G, mem)
    out.append('== %s (%s), 118, synthetic, one process' % (name, rec.name))
    out.append('G %.9f s (CPU %.9f s), complete %s, wall %.2f s, load at end %s, key %s' % (
        G, g['G_cpu_seconds'], end['complete'], end['wall_seconds'], '/'.join(end['loadavg']), g['key']))
    out.append('stages: %s' % ', '.join('%s %.2f' % kv for kv in sorted(g['by_stage'].items(), key=lambda kv: -kv[1])))
    out.append('nested: %s' % ', '.join('%s %.2f' % kv for kv in sorted(g['nested_total'].items(), key=lambda kv: -kv[1])))
    out.append('cells digest %s' % cells(rec, tag))
    out.append('peak anonymous+bank %d B with one bank; bank %d B; three banks by arithmetic %d B' % (
        mem['peak_anon_plus_bank'], mem['bank_bytes'], mem['three_bank_equivalent']))
    out.append('scenario, budget formula ceil(I + 133.5 G) + 7200 with this G: %d s = %.2f h = %.2f days' % (
        quote, quote / 3600, quote / 86400))
    for hours in (48, 64):
        room = hours * 3600 - TAIL - I
        out.append('scenario, %d h limit: quote is %.2f times the limit; G is %.2f times the largest admitted G; '
                   'equal streams needed if the 133.5 G part divided evenly: %d' % (
                       hours, quote / (hours * 3600), G / (room / 133.5), math.ceil(133.5 * G / room)))
Ga, mem = res['tree A']
out.append('== comparisons')
out.append('tree A G over tree B G: %.2f; tree A minus tree B: %.2f s' % (Ga / res['tree B'][0], Ga - res['tree B'][0]))
out.append('a02 G on 241 over tree A G on 118: %.2f (different tree, host, load and data; not a like-for-like ratio)' % (G241 / Ga))
out.append('cells digest equal between tree A and tree B: %s' % (cells(rec_a, 'A_full_01') == cells(rec_b, 'B_full_02')))
anon = mem['peak_anon_plus_bank'] - mem['bank_bytes']
for hours in (48, 64):
    n = math.ceil(133.5 * Ga / (hours * 3600 - TAIL - I))
    shared, apart = 3 * mem['bank_bytes'] + n * anon, n * (3 * mem['bank_bytes'] + anon)
    out.append('scenario, tree A, %d streams (%d h): memory if the three banks are shared %d B = %.2f GiB, '
               'if every stream holds its own %d B = %.2f GiB; 241 MemTotal %d B = %.2f GiB' % (
                   n, hours, shared, shared / 2 ** 30, apart, apart / 2 ** 30, RAM_241, RAM_241 / 2 ** 30))
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
