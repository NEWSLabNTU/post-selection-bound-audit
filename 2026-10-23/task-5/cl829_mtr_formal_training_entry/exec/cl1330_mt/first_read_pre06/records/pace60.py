"""How fast the 06 part read between the looks, from the saved looks; the same part under the brake of 40 MB/s alone; and the processor time. Prints only."""
import json
import re
from datetime import datetime
from pathlib import Path

S = Path(__file__).resolve().parent / 'site'
T = lambda x: datetime.strptime('2026-12-26 ' + x, '%Y-%m-%d %H:%M:%S').timestamp()
end = json.loads((S / 'final/planted__root__admin__HANDED_20261006.json').read_text('utf-8'))
one = lambda f, p: float(re.search(p, (S / f).read_text('utf-8')).group(1))
points = [('start', T('06:47:41'), 0.), ('look 6', T('07:13:10'), 1e9 * one('b04_6.txt', r'1725663 .*?, ([\d.]+) GB so far')), ('look 8', T('09:41:20'), 1e9 * one('b04_8.txt', r'1725663 .*?, ([\d.]+) GB so far')),
          ('c02', T('09:41:56'), one('c02_1.txt', r'rchar: (\d+)')), ('end', T('10:48:43'), float(end['bytes']))]
for (a, t, x), (b, u, y) in zip(points, points[1:]):
    print('%-7s to %-7s %6.1f min  %6.1f GB  %5.1f MB/s' % (a, b, (u - t) / 60, (y - x) / 1e9, (y - x) / 1e6 / (u - t)))
print('under the brake alone, 40 MB/s: at least %.0f min of %.0f' % (end['bytes'] / 40e6 / 60, end['seconds'] / 60))
e, c = re.search(r'pid 1725663\s+(\d+)\s+(\d+)', (S / 'c02_1.txt').read_text('utf-8')).groups()
print('processor time %s s of %s s' % (c, e))
print('labels read to main result sealed %.0f min; start to main result %.0f min; C %.0f min' % ((T('09:48:49') - T('07:08:10')) / 60, (T('09:48:49') - T('06:47:41')) / 60, (T('10:48:38') - T('09:49:25')) / 60))
