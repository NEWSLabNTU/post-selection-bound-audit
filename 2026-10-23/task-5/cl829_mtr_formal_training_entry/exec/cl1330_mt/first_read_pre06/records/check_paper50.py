"""The correction paper against the files on this PC: every digest of its table of section one, the counts of files changed / added / the same against the list the signed lock pins,
the names of the candidate and of the program list, and no open field. Read only. Usage: -B -X utf8 check_paper50.py <paper> <its sha256 out of the order>"""
import json, re, sys
from hashlib import sha256
from pathlib import Path
M = Path(__file__).resolve().parents[2]
W, R = M / 'first_read_two_kept', M / 'first_read_final'
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
paper, told = Path(sys.argv[1]), sys.argv[2]
bad = 0
def show(name, seen, want):
    global bad
    ok = seen == want
    bad += not ok
    print('ok  ' if ok else 'BAD ', name, '| observed', seen, '| expected', want)
show('digest of the paper', H(paper), told)
text = paper.read_text('utf-8')
table = text.split('## 一　')[1].split('## 二　')[0]
want = {'PROGRAMS_MTR_WOMD_20261225_r3.json': W, 'staged_r11.py': W / 'code', 'seed41.py': W / 'code', 'joint41.py': W / 'code', 'store41.py': W / 'code', 'check_records42.py': W / 'code',
        'SHAPES42.txt': W / 'code', 'kept43.py': W / 'code', 'RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json': W, 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md': W}
for name, folder in want.items():
    row = [l for l in table.splitlines() if l.startswith('|') and name in l]
    show('row of ' + name, [re.findall(r'[0-9a-f]{64}', l) for l in row], [[H(folder / name)]])
def files(p):
    d = json.loads(Path(p).read_bytes())
    rows = d.get('files', d.get('code', d)) if isinstance(d, dict) else d
    return {(k['path'] if isinstance(k, dict) else k[0]): (k['sha256'] if isinstance(k, dict) else k[1]) for k in rows} if isinstance(rows, list) else dict(rows)
new, old = files(W / 'PROGRAMS_MTR_WOMD_20261225_r3.json'), files(R / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json')
show('files old, new', (len(old), len(new)), (80, 81))
changed = sorted(k for k in new if k in old and new[k] != old[k])
show('changed', changed, sorted(['SHAPES42.txt', 'check_records42.py', 'joint41.py', 'seed41.py', 'staged_r11.py', 'store41.py']))
show('added, gone', (sorted(set(new) - set(old)), sorted(set(old) - set(new))), (['kept43.py'], []))
show('the same', sum(new.get(k) == v for k, v in old.items()), 74)
show('fit29 files the same', sum(k.startswith('fit29/') and new[k] == old.get(k) for k in new), 32)
show('labels41, prelabel41, projection39, endpoint40 the same', [new[k] == old[k] for k in ('labels41.py', 'prelabel41.py', 'projection39.py', 'endpoint40.py')], [True] * 4)
show('the old list is the one the lock pins', H(R / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json')[:8], '6915eaf0')
sys.path.insert(0, str(W / 'code')); sys.dont_write_bytecode = True
import release41 as r
show('open fields in the paper', text.count(r.OPEN), 0)
show('says MTR WOMD', 'MTR WOMD' in text, True)
print('RESULT bad', bad)
