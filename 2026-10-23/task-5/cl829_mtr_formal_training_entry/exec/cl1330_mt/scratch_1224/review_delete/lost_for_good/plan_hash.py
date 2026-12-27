"""How much would have to be hashed to know which small contents on C: (in the list, below 3 MB, no npz) are not on D:."""
import os, re
from collections import Counter, defaultdict
from pathlib import Path
import common_lost as K
c = [x for x in K.rows('inv_c.tsv') if K.ent(x[0])]
d = K.rows('inv_d.tsv')
print('C listed', len(c), 'D', len(d), 'GB D %.1f' % (sum(x[1] for x in d) / 1e9))
z = [x for x in c if 0 < x[1] < 3e6 and not x[0].lower().endswith(('.npz', '.npy', '.pyc'))]
print('small on C', len(z), 'GB %.2f' % (sum(x[1] for x in z) / 1e9))
sz = {x[1] for x in z}; dd = [x for x in d if x[1] in sz]
print('of these sizes on D', len(dd), 'GB %.2f' % (sum(x[1] for x in dd) / 1e9))
ds = {x[1] for x in d}
print('C small with a size seen on D', sum(x[1] in ds for x in z), 'GB %.2f' % (sum(x[1] for x in z if x[1] in ds) / 1e9), 'without', sum(x[1] not in ds for x in z))
big = [x for x in c if x[1] >= 3e6]
print('3 MB and more on C', len(big), 'GB %.1f' % (sum(x[1] for x in big) / 1e9), Counter(os.path.splitext(x[0])[1] for x in big).most_common(12))
late = [x for x in K.rows('inv_c.tsv') if max(x[2], x[3]) >= K.T0]
print('changed or made after 01:17 on C (whole scratch folder)', len(late)); [print('  ', x) for x in late[:40]]
import time
newest = sorted(c, key=lambda x: -max(x[2], x[3]))[:8]
for x in newest: print(time.strftime('%F %T', time.localtime(x[2])), time.strftime('%F %T', time.localtime(x[3])), x[0][len(K.S)+1:])
newest = sorted((x for x in K.rows('inv_c.tsv') if not K.ent(x[0])), key=lambda x: -max(x[2], x[3]))[:8]
print('outside of the list')
for x in newest: print(time.strftime('%F %T', time.localtime(x[2])), time.strftime('%F %T', time.localtime(x[3])), x[0][len(K.S)+1:])
