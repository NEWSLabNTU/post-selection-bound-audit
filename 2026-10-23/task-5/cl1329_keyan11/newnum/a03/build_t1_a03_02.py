"""Research 11, CL1329. PC-only: T1 candidate files on the same special edition as the K6 new number, so that
the K6 positive control tests the reader the T1 reading would use. Candidate only: nothing is installed,
released or reviewed here; the T1 release keeps its own authority.
Usage: python -I -B build_t1_a03_01.py <T5 root> <K6 build folder> <output folder name (new)>
"""
import difflib, hashlib, json, re, sys
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
HOME = T5 / 'cl1329_keyan11/newnum/a03'
K, OUT = HOME / sys.argv[2], HOME / sys.argv[3]
MAIN = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def src(rel, digest):
    b = (T5 / rel).read_bytes()
    assert sha(b) == digest, (rel, sha(b))
    return b.decode('utf-8')


def edit(text, old, new):
    assert text.count(old) == 1 and old != new, (old[:60], text.count(old))
    return text.replace(old, new)


def listing(text):
    found = re.findall(r'^    for k in \[[^\]]*\]:$', text, re.M)
    assert len(found) == 1
    return found[0]


assert sys.flags.isolated and not OUT.exists()
a02 = src('cl1324_keyan10/dense/numeric_a02_r2/' + MAIN, 'ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c')
k6 = (K / 'numeric_a03' / MAIN).read_text('utf-8')
assert sha(k6.encode()) == '57999998665006c521ea58072cab9c1c025541f096c07d99fa30bb23f67ec4b5'
t1 = src('cl1321_keyan10/candidate/t1/main.py', 'bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893')
# _01 took the cl1321 T1 main and changed only its member list; the K6 main also carries the step C2 edit of
# tree E, so that result was not the shared path and the script stopped at its own comparison. _02 goes the
# other way: the K6 main plus the T1 lines of cl1321, each put between the same two neighbouring lines.
assert listing(t1) == listing(a02) != listing(k6)
a_lines, t_lines, lines = a02.split('\n'), t1.split('\n'), k6.split('\n')
for tag, i1, i2, j1, j2 in reversed(difflib.SequenceMatcher(None, a_lines, t_lines, autojunk=False).get_opcodes()):
    if tag == 'equal':
        continue
    assert tag == 'insert' and 0 < i1 < len(a_lines), (tag, i1, i2)
    spots = [p for p in range(1, len(lines)) if lines[p - 1] == a_lines[i1 - 1] and lines[p] == a_lines[i1]]
    assert len(spots) == 1, (a_lines[i1 - 1], spots)
    lines[spots[0]:spots[0]] = t_lines[j1:j2]
new_main = '\n'.join(lines)
compile(new_main, 'main', 'exec')
only_t1 = [l for l in difflib.ndiff(k6.splitlines(), new_main.splitlines()) if l[:2] in ('+ ', '- ')]
old_t1 = [l for l in difflib.ndiff(a02.splitlines(), t1.splitlines()) if l[:2] in ('+ ', '- ')]
assert only_t1 == old_t1 and len(only_t1) == 3 and all(l.startswith('+ ') for l in only_t1), only_t1
m = sha(new_main.encode())
link = src('cl1321_keyan10/candidate/t1/link18.py', 'f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48')
link = edit(link, "MERGED='bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893'", "MERGED='%s'" % m)
raw =(T5 / 'cl1321_keyan10/t1_revision/site18_pc.py').read_bytes()
assert sha(raw).startswith('611ab8fd820f5c1d')
site = raw.decode('utf-8')
site = edit(site, "LINK = 'f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48'", "LINK = '%s'" % sha(link.encode()))
site = edit(site, "MAIN = 'bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893'", "MAIN = '%s'" % m)
for n, t in (('link18', link), ('site18_pc', site)):
    compile(t, n, 'exec')
OUT.mkdir()
out = {'main.py': new_main, 'link18.py': link, 'site18_pc.py': site}
for n, t in out.items():
    with (OUT / n).open('x', encoding='utf-8', newline='') as f:
        f.write(t)
    assert (OUT / n).read_bytes() == t.encode('utf-8')
rows = ['T1 candidate on the special edition of the K6 new number (candidate only, not installed, not reviewed)',
        'K6 main            %s' % sha(k6.encode()),
        'T1 main (this)     %s' % m,
        'T1 main (cl1321)   %s' % sha(t1.encode()),
        'lines in the T1 main that the K6 main does not have: %d' % len(only_t1)] + ['   ' + l for l in only_t1] + [
        'the same three lines separate the cl1321 T1 main from the a02 K6 main: %s' % (only_t1 == old_t1),
        'link18.py          %s (MERGED = T1 main)' % sha(link.encode()),
        'site18_pc.py       %s (LINK, MAIN updated)' % sha(site.encode()),
        'shared with the K6 new number without change: every file of the numeric tree other than the main',
        '   (cl240_core.py, menu28.so, draws.py, reader_r2.py, member table, release binding)',
        'still separate for T1: tables21.py and gain20.py of cl1321 (unchanged), the T1 kit, its review and its release']
with (OUT / 'T1_A03.txt').open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(rows) + '\n')
print('\n'.join(rows))
