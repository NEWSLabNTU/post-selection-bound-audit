"""Builds a made-up BASE below this folder and keeps a ledger of everything it makes, counted while it is made (not by walking afterwards).
Usage: build.py <A|B|C> ; A: 12 entries, about 30,000 files in 4,000 folders. B: 154 entries with the names of the real list, a tenth of its files and folders, its links.
C: a small one."""
import ast
import json
import os
import random
import stat
import sys
import time
import _winapi
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
which = sys.argv[1]
W = HERE / ('world_' + which)
assert str(W).startswith('D:\\') and not W.exists()
R = random.Random(20261224)
L = lambda p: '\\\\?\\' + str(p)
BASE, KEPT, OUT = W / 'scratch', W / 'kept', W / 'outside'
for x in (BASE, KEPT, OUT):
    x.mkdir(parents=True)
t0 = time.perf_counter()
blob = os.urandom(1 << 20)
WORDS = ['数据', '运行目录', '自造账本 与 空格', 'scene_', 'ledger', 'out', 'batch_00', 'tmp', '第三轮', 'records.d', 'a', 'review-']
stays_files, stays_dirs, stays_links, entries = {}, [], [], []


def put(p, b):
    with open(L(p), 'xb') as f:
        f.write(b)


class Entry:
    def __init__(self, rel):
        self.p = str(BASE / rel)
        self.files = self.folders = self.links = self.bytes = 0
        os.makedirs(L(os.path.dirname(self.p)), exist_ok=True)
        os.mkdir(L(self.p))
        self.dirs, self.all, self.ro_dirs, self.ro_files, self.deep, self.longest, self.hard = [(self.p, 0)], [], 0, 0, 0, 0, 0
        entries.append(self)

    def folder(self, parent, depth, name):
        q = parent + '\\' + name
        os.mkdir(L(q))
        self.folders += 1
        self.dirs.append((q, depth))
        self.deep, self.longest = max(self.deep, depth), max(self.longest, len(q))
        return q

    def file(self, where, name, b):
        q = where + '\\' + name
        put(q, b)
        self.files += 1
        self.bytes += len(b)
        self.all.append((q, len(b)))
        self.longest = max(self.longest, len(q))
        return q

    def fill(self, nfiles, nfolders, depth=12, flat=False):
        """nfiles more files, nfolders more folders; the first ones make a chain down to the greatest depth."""
        p, d = self.p, 0
        for i in range(nfolders):
            if i < depth:
                q, k = p, d
            else:
                while True:
                    q, k = R.choice(self.dirs)
                    if k < depth:
                        break
            p, d = self.folder(q, k + 1, R.choice(WORDS) + str(i)), k + 1
        for i in range(nfiles):
            q = self.dirs[-1][0] if flat else R.choice(self.dirs)[0]
            n = R.choice((0, 7, 300, 900, 2500, 5000))
            a = R.randrange(1 << 19)
            self.file(q, R.choice(WORDS) + '%d.txt' % i, blob[a:a + n])

    def second_names(self, n, other=None):
        for i in range(n):
            q, b = R.choice(self.all)
            e = other or self
            new = R.choice(e.dirs)[0] + '\\second_%d_%d.lnk' % (len(e.all), i)
            os.link(L(q), L(new))
            e.files += 1
            e.bytes += b
            e.hard += 1

    def junction(self, to, name):
        q = self.p + '\\' + name
        _winapi.CreateJunction(str(to), q)
        self.links += 1

    def readonly(self, nfiles, ndirs):
        for q, _ in R.sample(self.all, min(nfiles, len(self.all))):
            os.chmod(L(q), stat.S_IREAD); self.ro_files += 1
        for q, _ in R.sample(self.dirs, min(ndirs, len(self.dirs))):
            os.chmod(L(q), stat.S_IREAD); self.ro_dirs += 1


def stay_file(p, b, ro=False):
    os.makedirs(L(p.parent), exist_ok=True)
    put(p, b)
    if ro:
        os.chmod(L(p), stat.S_IREAD)
    s = os.lstat(L(p))
    stays_files[str(p)] = [len(b), sha256(b).hexdigest(), s.st_mtime_ns, s.st_file_attributes]


def stays(nfolders, nfiles):
    for i in range(nfolders):
        for j in range(nfiles // nfolders):
            stay_file(BASE / ('w/留下的_%d' % (i % 9)) / ('d%d' % i) / ('f%d.txt' % j), blob[i * 10 + j:i * 10 + j + 200], ro=j % 11 == 0)
    stay_file(BASE / 'at_the_top.txt', b'stays')


if which == 'A':
    plan = [('makeup41', 1500, 300), (r'w\run41\v2', 11000, 1500), (r'w\run41\v3', 600, 90), (r'w\ff10', 3000, 500), (r'w\ff10_t1', 2000, 350), (r'w\ff10_t2', 2000, 350),
            (r'w\自造 复核', 2000, 400), (r'w\review26', 1500, 260), (r'w\ledger41_meet2', 200, 40), (r'w\pfcase', 6000, 60), (r'w\tq', 300, 120)]
    for rel, nf, nd in plan:
        Entry(rel).fill(nf, nd, flat=rel.endswith('pfcase'))
    big = Entry(r'w\big3')
    big.fill(8, 14)
    for i in range(8):
        big.file(big.dirs[i][0], 'big_%d.h5' % i, blob * 64)
    stays(180, 1980)
    for name in (r'w\ff10.txt', r'w\ff10_t1_keep\a.txt', r'w\run41\v2_keep\b.txt', r'w\run41\v22', r'w\big\c.txt'):
        stay_file(BASE / name, name.encode() * 5)
    E = {e.p[len(str(BASE)) + 1:]: e for e in entries}
    for e in entries[:9]:
        e.second_names(max(5, len(e.all) // 60))
    E[r'w\ff10'].second_names(25, E[r'w\ff10_t2']); E[r'w\ff10_t2'].second_names(25, E['makeup41'])      # second names across two entries, both in the list
    E['makeup41'].junction(BASE / 'w/留下的_1', 'to_what_stays')
    E['makeup41'].junction(E[r'w\ff10'].dirs[5][0], 'to_a_later_entry')
    E[r'w\ff10'].junction(E['makeup41'].dirs[5][0], 'to_an_entry_gone_by_then')
    E[r'w\ff10'].junction(E[r'w\ff10'].p, 'to_itself')
    E[r'w\run41\v2'].junction(E[r'w\run41\v2'].dirs[1][0], '中文 联接')
    E[r'w\run41\v2'].junction(BASE, 'to_BASE_itself_child_w') if False else E[r'w\run41\v2'].junction(BASE / 'w', 'to_w')
    E[r'w\tq'].junction(E['makeup41'].p + '\\to_what_stays', 'through_a_link')
    for i in range(4):
        E[r'w\tq'].junction(BASE / 'w' / ('留下的_%d' % (i + 2)) , 'j%d' % i)
    tmp = BASE / 'w' / 'soon_gone'; tmp.mkdir(); E[r'w\big3'].junction(tmp, 'end_not_there'); tmp.rmdir()
    for e in entries:
        e.readonly(len(e.all) // 50 + 1, len(e.dirs) // 50 + 1)
    j = BASE / 'w/留下的_0/into_an_entry'; _winapi.CreateJunction(E[r'w\ff10'].p, str(j)); stays_links.append([str(j), E[r'w\ff10'].p])
else:
    rows = ast.literal_eval('[' + (HERE.parent / 'real_list.txt').read_text('utf-8') + ']')
    cut = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad' + '\\'
    if which == 'C':
        rows = rows[-20:]
    for p, nf, nd, nl, _ in rows:
        assert p.startswith(cut)
        e = Entry(p[len(cut):])
        e.fill(max(1, round(nf / 10)), max(1, round(nd / 10)), flat=nf > 40 * nd)
    stays(70, 770)
    for e, (_, _, _, nl, _) in zip(entries, rows):
        for i in range(nl):
            e.junction(BASE / 'w' / ('留下的_%d' % (i % 9)), 'link_%d' % i)
        e.readonly(1, 1)

for p, b in (('one.txt', b'one'), ('二.txt', '二'.encode()), ('sub/three.txt', b'333')):
    (KEPT / p).parent.mkdir(exist_ok=True); (KEPT / p).write_bytes(b)
m = 'sha256\tbytes\tcopies\tpath\tfrom\tequal\n' + ''.join('%s\t%d\t1\t%s\tsomewhere\tyes\n' % (sha256((KEPT / p).read_bytes()).hexdigest(), (KEPT / p).stat().st_size, p) for p in ('one.txt', '二.txt', 'sub/three.txt'))
(KEPT / 'MANIFEST.tsv').write_bytes(m.encode())
(OUT / 'precious.txt').write_bytes(b'must stay')
(W / 'word.txt').write_bytes('删'.encode())
for a, ds, fs in os.walk(L(BASE)):                       # only the folders that stay: every folder that is no entry and lies in none
    ds[:] = [d for d in ds if not os.path.isjunction(os.path.join(a, d)) and not any(os.path.join(a, d)[4:].lower() == e.p.lower() for e in entries)]
    stays_dirs += [os.path.join(a, d)[4:] for d in ds]
ledger = dict(entries=[[e.p, e.files, e.folders, e.links, e.bytes] for e in entries], stays_files=stays_files, stays_dirs=stays_dirs, stays_links=stays_links,
              kept_sha=sha256((KEPT / 'MANIFEST.tsv').read_bytes()).hexdigest())
(W / 'ledger.json').write_text(json.dumps(ledger, ensure_ascii=False), 'utf-8')
print('entries', len(entries), 'files', sum(e.files for e in entries), 'folders below', sum(e.folders for e in entries), 'links', sum(e.links for e in entries), 'bytes', sum(e.bytes for e in entries))
print('deepest', max(e.deep for e in entries), 'longest path', max(e.longest for e in entries), 'read-only files', sum(e.ro_files for e in entries), 'read-only folders', sum(e.ro_dirs for e in entries), 'second names', sum(e.hard for e in entries))
print('stay: files', len(stays_files), 'folders', len(stays_dirs), 'links', len(stays_links), '| built in', round(time.perf_counter() - t0, 1), 's')
