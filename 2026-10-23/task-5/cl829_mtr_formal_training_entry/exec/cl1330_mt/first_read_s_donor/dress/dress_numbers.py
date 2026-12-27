"""All numbers of the label-free pass that the delivery names, one per line, from the unpacked files (unpack_dress.py) and from nothing else.
No count of forecasts outside or tied is printed: the dispatch asks for no reading. Usage: dress_numbers.py <folder> <sha256 of the release>"""
import json
import re
import sys
import time
from hashlib import sha256
from pathlib import Path

O, PIN = Path(sys.argv[1]), sys.argv[2]
J = lambda n: json.loads((O / n).read_text('utf-8'))
T = lambda s: time.mktime(time.strptime(s[:19].replace('T', ' '), '%Y-%m-%d %H:%M:%S'))
g = lambda x: '%.1e' % x
f = lambda t: time.strftime('%m-%d %H:%M:%S', time.localtime(t))
SEEDS = (20261006, 20261007, 20261008)
if sha256((O / 'RELEASE.json').read_bytes()).hexdigest() != PIN:
    sys.exit('another release')
mm, plain = J('RELEASE.json')['science']['tolerance']
got = {s: J('PRELABEL_%d.json' % s) for s in SEEDS}
A = {s: J('START_prelabel_%d_01.json' % s) for s in SEEDS}
Z = {s: J('EXIT_prelabel_%d_01.json' % s) for s in SEEDS}
for s in SEEDS:
    x = got[s]
    if x['release'] != PIN or x['seed'] != s:
        sys.exit('a receipt of something else')
    print('%d ended with rc %d, windows %d, label source: %s, unrecorded %s, stage on the stand-in %s' % (s, Z[s]['rc'], x['windows'], x['label_source'], x['unrecorded'], x['stage_on_the_stand_in']))
    r = x['read_seconds']
    print('%d time %d s = %.2f h, peak %d MB, read %.1f GB in %d files' % (s, x['seconds'], x['seconds'] / 3600, x['peak_mb'], x['bytes'] / 1e9, x['files']),
          '| time in the reading calls %s' % (r if isinstance(r, str) else '%d s, there %.0f MB/s, over the whole time %.0f MB/s' % (r, x['bytes'] / 1e6 / max(1, r), x['bytes'] / 1e6 / x['seconds'])))
    d = x['S0_F_to_C_mm']
    print('%d S0 of F to S0 of C, mm: mean %.3f median %.3f largest %.3f windows %d' % (s, d['mean'], d['median'], d['largest'], d['windows']))
    print('%d two fits, mm: %s' % (s, ' '.join('%s %s' % (k, g(x['apart_mm'][k])) for k in ('threshold_N6', 'threshold_S', 'C', 'W1', 'W2', 'W4'))), '| windows measured', x['apart_windows'])
    print('%d two copies of the features: %s, unequal speeds %d' % (s, g(x['apart_feature']), x['unequal']))
    print('%d below a hundredth of 1e-7 mm and 1e-10: %s' % (s, x['below_a_hundredth']))
    print('%d windows where the two rules of constant velocity differ: %d, without one: %d' % (s, x['cv_rules_differ'], x['cv_absent']))
big, feat = max(max(x['apart_mm'].values()) for x in got.values()), max(x['apart_feature'] for x in got.values())
print('largest of all three: fits %s mm, features %s | tolerance dispatched 1e-7 mm and 1e-10, a hundredth 1e-9 and 1e-12 | the pass tried %s and %s' % (g(big), g(feat), g(mm / 10), g(plain)))
print('fits and features below a hundredth, compared here:', big <= 1e-9 and feat <= 1e-12, '| by the receipts:', all(x['below_a_hundredth'] for x in got.values()))
a, z = min(T(A[s]['at']) for s in SEEDS), max(T(Z[s]['at']) for s in SEEDS)
total = sum(x['bytes'] for x in got.values())
print('all three side by side: from %s to %s = %.2f h' % (f(a), f(z), (z - a) / 3600))
print('peaks of the three processes together at most %d MB' % sum(x['peak_mb'] for x in got.values()))
print('read by the three %.0f GB, over the whole time %.0f MB/s' % (total / 1e9, total / 1e6 / max(1, z - a)))
c = [x for x in (O / 'chain.txt').read_text('utf-8').splitlines() if re.search(r'check rc|prelabel rc|FINISHED|eight accepted', x)]
print('chain:', ' | '.join(c))
b = (O / 'govern.log').read_text('utf-8')
print('brake:', len(b.splitlines()), 'lines,', len(re.findall(r'-> 3\.0 MB', b)), 'of them at the floor of 3 MB/s')
print('ledgers accepted on 241:', len(list(O.glob('ACCEPTED_0*.json'))))
