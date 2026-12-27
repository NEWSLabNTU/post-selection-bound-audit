"""PC, read-only. Prints, from the saved SSH records 9719-9870 on 241, every place that shows process 531296
(the closed a02 worker), with the record's time, so that its CPU seconds can be followed in time.
Usage: python -I -B a02_cpu_samples_01.py <ssh_log folder>"""
import json, re, sys
from pathlib import Path
for n in range(9719, 9871):
    d = Path(sys.argv[1]) / ('%d_10.4.42.241' % n)
    o = d / 'stdout.txt'
    if not o.is_file():
        continue
    t = o.read_text('utf-8', 'replace')
    if '531296' not in t:
        continue
    m = json.loads((d / 'meta.json').read_text('utf-8'))
    print('==', n, m['start'], m['end'], 'rc', m['rc'])
    for x in re.finditer('531296', t):
        print('   ', t[max(0, x.start() - 260):x.end() + 420].replace('\n', ' | '))
        break
    c = re.findall(r'[^\n]{0,120}(?:cpu|CPU|utime|stime|TIME)[^\n]{0,200}', t)
    for line in c[:6]:
        print('   cpu>', line)
