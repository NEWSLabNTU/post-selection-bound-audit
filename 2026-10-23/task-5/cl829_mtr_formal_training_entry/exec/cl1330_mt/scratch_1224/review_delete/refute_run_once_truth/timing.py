import time, importlib.util, json, sys
from lib import *
w = world('time', 4, 150, 5, 84000)          # 3,000 files of 84 kB in 600 folders: the average size of the real list
time.sleep(1)
s = importlib.util.spec_from_file_location('d', SCRIPT); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
c = json.loads((w / 'c.json').read_text('utf-8'))
for k in ('BASE', 'KEPT', 'KEPT_SHA', 'RECEIPT'): setattr(m, k, c[k])
m.ENTRIES = [tuple(e) for e in c['ENTRIES']]
a = time.perf_counter(); m.check(); b = time.perf_counter(); m.state(); d = time.perf_counter()
rc = m.main(['delete', SHA, str(w / 'words.txt')]); e = time.perf_counter()
n = 3000 + 604
print('rc', rc, 'look %.2f s, %.0f us each' % (b - a, (b - a) / n * 1e6), '| delete run in all %.2f s, %.0f us each' % (e - d, (e - d) / n * 1e6), '| at this rate for 409,613 things: %.0f s, of it the look %.0f s' % ((e - d) / n * 409613, (b - a) / n * 409613))
