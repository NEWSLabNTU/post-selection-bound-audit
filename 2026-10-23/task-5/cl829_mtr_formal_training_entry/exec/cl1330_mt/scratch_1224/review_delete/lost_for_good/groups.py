"""Sizes of the groups worth keeping: small files whose content is not on D:, without made-up data."""
import os, re
from collections import Counter
import common_lost as K
size = {x[0][len(K.S) + 1:].replace('\\', '/'): x[1] for x in K.rows('inv_c.tsv')}
D, C = set(), {}
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l:
        h, p = l.split('\t', 1)
        if p.startswith(K.R): D.add(h)
        else: C[p[len(K.S) + 1:].replace('\\', '/')] = h
def g(name, rx, notrx=r'/(set|index|ledgers|inputs|converted|bound|private)/'):
    r = [p for p in C if re.match(rx, p) and not re.search(notrx, p)]
    m = [p for p in r if C[p] not in D]
    print('%-46s files %6d %8.2f MB, of these content not on D %6d %7.2f MB %s' % (name, len(r), sum(size[p] for p in r) / 1e6, len(m), sum(size[p] for p in m) / 1e6, dict(Counter(os.path.splitext(p)[1] or '(none)' for p in m).most_common(5))))
g('review26/c_break/runs', r'w/review26/c_break/runs/')
g('review26/stops_refute/runs', r'w/review26/stops_refute/runs/')
g('review26 other (free_area, rel, verify, ...)', r'w/review26/(?!c_break|stops_refute|labels)')
g('review26/labels without full', r'w/review26/labels/(?!full)')
g('review41/one_shot', r'w/review41/one_shot/')
g('review41/evidence', r'w/review41/evidence/')
g('review41 other', r'w/review41/(?!one_shot|evidence)')
g('review41d', r'w/review41d/'); g('review41e', r'w/review41e/'); g('review41g', r'w/review41g/'); g('review41h', r'w/review41h/')
g('ff*_rev*, ff1_review', r'w/ff(\d+_rev\d|1_review)/')
f = [p for p in size if p.startswith('w/review26/labels/full/') and p.count('/') == 4]
print('labels/full, top level', len(f), 'MB %.2f' % (sum(size[p] for p in f) / 1e6), [(p.split('/')[-1], size[p]) for p in f])
f = [p for p in size if p.startswith('w/review26/labels/full/')]
print('labels/full, all', len(f), 'MB %.1f' % (sum(size[p] for p in f) / 1e6))
print('all of it with the sets left out, every review folder:'); g('sum', r'w/(review(26|41[a-z]*)|ff\d+_rev\d|ff1_review)/')
