"""The hours of the four single seeds on the real ledgers with made-up truth, from the saved journals; beside them what the delivery says. Observed | written."""
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parent
z = (R.parents[1] / 'first_read_two_kept/records/site/z12_2.txt').read_text('utf-8')
c = (R / 'site/c03_1.txt').read_text('utf-8')
S = lambda x: sum(float(v) * k for v, k in zip(x.split(':'), (3600, 60, 1)))
text = Path(sys.argv[1]).read_text('utf-8')
bad = 0


def row(name, start, f, main, end):
    global bad
    v = ['%d 分钟' % round((b - a) / 60) for a, b in ((start, end), (start, main), (f, main))]
    line = [x for x in text.split('\n') if x.startswith('|') and name in x and x.count('分钟') == 3]
    have = re.findall(r'\d+ 分钟', line[0]) if len(line) == 1 else line
    bad += have != v
    print(name, v, '|', have, 'ok' if have == v else 'BAD')


for s in ('06', '07', '08'):
    line = z.split('-- 202610' + s + '\n')[1].split('\n')[0]
    at = {k: S(t) for t, k in re.findall(r'([\d:.]+) \d+ (F|F_product);', line)}
    one = lambda k: S(re.search(r'([\d:]+\.\d\d)\d* %s_202610%s_01\.json' % (k, s), z).group(1))
    row('12-25，' + s, one('START'), at['F'], at['F_product'], one('EXIT'))
f, m = (S(re.search(r'"arm":"%s","at":"2026-12-26T([\d:]+)' % k, c).group(1)) for k in ('F', 'F_product'))
row('这一趟，06', S('6:47:41'), f, m, S('10:48:43'))
print('labels in memory to main result: %.1f min | written 2 小时 41 分' % ((m - S('7:08:10')) / 60))
print('BAD', bad)
sys.exit(bad)
