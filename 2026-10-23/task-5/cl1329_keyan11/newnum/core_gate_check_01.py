"""Research 11, CL1329. Static replay of the core-digest admission of the real K6 entry for the
timing trees. No server access, no import of any tree module.

The real entry is series19.consume241 -> main.bind(cfg, ...) with scope E9 -> need(cfg["code"]==code()).
code() in main_candidate_CL1318.py compares the digest of each listed core file with the member
table dev35.tar.sha256. This script reads that list out of the main file's own text, takes the
member table from the tree A source, and compares, for tree A, tree B and tree E, the digest each
tree carries for every listed file. Tree digests come from treeA.manifest.tsv, treeB.manifest.tsv
and DIFF_A_TO_E_01.tsv (tree E = tree A with the five files of that table replaced).
It also lists the digests bound by projection_bindings.CORE and which lines of my synthetic
drivers enter the candidate (to show whether bind() was ever on their path).
Usage: python -B core_gate_check_01.py <T5 root> <output file (new)>
"""
import ast, hashlib, re, sys
from pathlib import Path

T5, dst = Path(sys.argv[1]), sys.argv[2]
K = T5 / 'cl1329_keyan11/k6sim'
A_SRC = T5 / 'cl1324_keyan10/dense/numeric_a02_r2'
DEV = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
MAIN = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py'


def manifest(name):
    d = {}
    for line in (K / name).read_text('utf-8').splitlines():
        left, origin = line.split('\t')
        digest, rel = left.split(None, 1)
        d[rel] = digest
    return d


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


tree = {'A': manifest('treeA.manifest.tsv'), 'B': manifest('treeB.manifest.tsv')}
tree['E'] = dict(tree['A'])
rows = [l.split('\t') for l in (K / 'equiv/DIFF_A_TO_E_01.tsv').read_text('utf-8').splitlines()[1:]]
for rel, step, a, e, *rest in rows:
    assert tree['A'][rel] == a, rel
    tree['E'][rel] = e

main_text = (A_SRC / MAIN).read_text('utf-8')
assert sha(A_SRC / MAIN) == tree['A'][MAIN]
lines = main_text.splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith('def code():'))
loop = next(i for i in range(start, start + 12) if lines[i].lstrip().startswith('for k in ['))
names = ast.literal_eval(lines[loop].strip()[len('for k in '):-1])
check_line = next(i for i in range(loop, loop + 4) if 'core digest' in lines[i])
bind_line = next(i for i, l in enumerate(lines) if 'need(cfg["code"]==code()' in l)
members = {}
table = A_SRC / (DEV + '.tar.sha256')
for l in table.read_text('utf-8').splitlines():
    members[l[66:]] = l[:64]

out = ['main_candidate_CL1318.py (tree A, %s): def code() at line %d, member loop at line %d (%d names), check at line %d: %s' % (
    tree['A'][MAIN][:8], start + 1, loop + 1, len(names), check_line + 1, lines[check_line].strip()),
    'bind() requires it for every scope other than synthetic, line %d: %s' % (bind_line + 1, lines[bind_line].strip()),
    'member table dev35.tar.sha256 %s, %d members' % (sha(table)[:8], len(members))]
s19 = (T5 / 'cl1327_keyan10/dense/k6r3/series19.py').read_text('utf-8').splitlines()
for i, l in enumerate(s19, 1):
    if 'main.bind(' in l or l.startswith('def consume241') or l.startswith('def one('):
        out.append('series19.py:%d: %s' % (i, l.strip()[:120]))
out.append('')
out.append('== replay of the member check, per tree (digest in the tree against the member table)')
for t in ('A', 'B', 'E'):
    bad = [(k, tree[t][DEV + '/' + k], members[k]) for k in names if tree[t][DEV + '/' + k] != members[k]]
    out.append('tree %s: %d of %d listed files equal the member table; %s' % (
        t, len(names) - len(bad), len(names), 'ADMITTED' if not bad else 'REFUSED at "core digest"'))
    for k, got, want in bad:
        out.append('   %s: tree %s, member table %s' % (k, got, want))
out.append('')
out.append('== files whose real digest enters cfg["code"] (list at the top of code()) and differ from tree A')
for t in ('B', 'E'):
    diff = sorted(rel.split('/')[-1] for rel in tree[t] if tree[t][rel] != tree['A'][rel])
    out.append('tree %s differs from tree A in: %s' % (t, ', '.join(diff)))
out.append('main_candidate_CL1318.py and reader_r2.py are in that list by their real digest: a tree that changes them has a new code identity, so a new configuration and a new reading')
out.append('')
out.append('== projection_bindings.CORE (release bindings carried by the seed and joint products)')
pb = (A_SRC / (DEV + '/womdr/projection_bindings.py')).read_text('utf-8')
for k, v in re.findall(r"'((?:frozen|cl298)/[a-z0-9_]+\.py)': '([0-9a-f]{64})'", pb):
    line = '%s bound to %s' % (k, v)
    for t in ('A', 'B', 'E'):
        line += '; tree %s %s' % (t, 'equal' if tree[t][DEV + '/' + k] == v else 'DIFFERENT ' + tree[t][DEV + '/' + k][:8])
    out.append(line)
out.append('')
out.append('== my synthetic drivers: lines that enter the candidate')
for name in ('k6synth_01.py', 'equiv/k6groups_01.py', 'equiv/k6groups_02.py'):
    text = (K / name).read_text('utf-8').splitlines()
    hits = [(i, l.strip()) for i, l in enumerate(text, 1) if re.search(r'series19\.one\(|\.one\(|consume241|\.bind\(|\.code\(', l)]
    out.append('%s: %s' % (name, '; '.join('line %d %s' % (i, l[:70]) for i, l in hits) or 'no call found'))
    out.append('   calls bind() or consume241(): %s' % any(re.search(r'consume241|\.bind\(', l) for i, l in hits))
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
