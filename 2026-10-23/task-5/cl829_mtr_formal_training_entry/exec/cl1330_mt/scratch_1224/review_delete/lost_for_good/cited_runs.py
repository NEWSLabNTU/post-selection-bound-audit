"""For the run folders that review results cite as evidence: what of them is not on D (small files), by kind; and for all review folders together."""
import os, re
from collections import Counter, defaultdict
import common_lost as K
size = {x[0][len(K.S) + 1:].replace('\\', '/'): x[1] for x in K.rows('inv_c.tsv')}
D, C = set(), {}
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l:
        h, p = l.split('\t', 1)
        if p.startswith(K.R): D.add(h)
        else: C[p[len(K.S) + 1:].replace('\\', '/')] = h
cited = [l.split('\t')[0] for l in (K.H / 'named_folders.txt').read_text('utf-8').split('\n') if l and 'wf_' in l]
def show(name, sel):
    n = b = 0; k = Counter(); one = set()
    for p in sel:
        if p in C and C[p] not in D and C[p] not in one: one.add(C[p]); n += 1; b += size[p]; k[os.path.splitext(p)[1] or '(none)'] += 1
    print('%-75s files %6d, contents not on D %5d, %7.2f MB %s' % (name, len(sel), n, b / 1e6, dict(k.most_common(6))))
runs = [f for f in cited if re.search(r'/runs/[^/]+$|run41/(v2|gen60)/[^/]+_\d+$|rel/(copy_retry|site_01)$|ff10/s07_refused$|t40/s0|ff8/s06|ff9_t4/s06|ff8/refA', f)]
for f in runs: show(f, [p for p in size if p.startswith(f + '/')])
al = [p for p in size if any(p.startswith(f + '/') for f in runs)]
show('ALL CITED RUN FOLDERS', al)
adm = [p for p in al if re.search(r'/(admin|orders|issue)/', p)]
show('   of these admin, orders, issue', adm)
rev = [p for p in size if re.match(r'w/[^/]*(review|_rev\d)[^/]*/', p)]
show('ALL REVIEW FOLDERS', rev)
show('   of these admin, orders, issue', [p for p in rev if re.search(r'/(admin|orders|issue)/', p)])
show('   of these .out and .json, no made-up set', [p for p in rev if p.endswith(('.out', '.json', '.jsonl', '.err')) and not re.search(r'/(set|index|ledgers|inputs|labels|bound|converted)/', p)])
