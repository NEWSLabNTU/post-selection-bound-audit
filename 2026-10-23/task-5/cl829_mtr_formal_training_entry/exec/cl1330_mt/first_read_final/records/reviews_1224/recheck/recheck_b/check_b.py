"""Read only: digests, claims of the watch instruction, open fields of the release draft, facts the page maker relies on."""
import json
import re
from hashlib import sha256
from pathlib import Path

R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
T5 = R.parents[3]
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
W = R / 'WATCH_MTR_WOMD_FIRST_READ_20261224.md'
J = R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json'
O = R / 'RELEASE_DRAFT_OPEN_FIELDS_20261224.txt'
print('T5', T5)
for p in (W, J, O, R / 'make_page42.py'):
    print(p.name, H(p), '{{' in p.read_text('utf-8'))
print('-- claims of the watch instruction')
for line in W.read_text('utf-8').splitlines():
    m = re.match(r'(C\d+) \| (sha|line) \| (\S+) \| (.*)$', line)
    if not m:
        continue
    tag, kind, path, rest = m.groups()
    p = T5 / path[3:].replace('\\', '/')
    if kind == 'sha':
        print(tag, H(p) == rest.strip(), p.name)
    else:
        n, c = rest.split(' | ', 1)
        want = re.fullmatch(r'contains "(.*)"', c)[1]
        print(tag, want in p.read_text('utf-8').splitlines()[int(n) - 1], p.name, n)
print('-- open fields')
d = json.loads(J.read_bytes())
wire = lambda x: (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')
print('canonical', wire(d) == J.read_bytes())
MARK = re.compile('TO_BE_FILLED|TBD|<[^<>]*>|待填|待签')
found = []


def walk(x, at):
    if isinstance(x, dict):
        for k, v in x.items():
            if MARK.search(k):
                found.append(at + '/' + k + ' (key)')
            walk(v, at + '/' + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, at + '/' + str(i))
    elif x is None or isinstance(x, str) and (MARK.search(x) or not x.strip()):
        found.append(at)


walk(d, '')
print(len(found), found)
print('same as the list', sorted(f[1:] for f in found) == sorted(O.read_text('utf-8').split()))
print('science', d['science'], '| labels kind', d['labels']['kind'])
print('-- receipts against the hundredth')
for s in (20261006, 20261007, 20261008):
    x = json.loads((R / ('dress/receipts_4/PRELABEL_%d.json' % s)).read_bytes())
    a = x['apart_mm']
    print(s, {k: ('%.2e mm' % (v * (1e3 if k == 'threshold_N6' else 1)), v * (1e3 if k == 'threshold_N6' else 1) < 1e-9) for k, v in a.items()}, 'feature', x['apart_feature'], x['apart_feature'] < 1e-12)
print('-- what the page maker reads')
n = (R / 'records/final32/second_fit_check41.txt').read_text('utf-8').splitlines()
print(len(n), repr(n[-1]))
for i, z in enumerate(n, 1):
    if 'independent' in z or 'import' in z or i in (9, 10):
        print('  ', i, z[:260])
c = (R / 'records/site241/b05_b06.txt').read_text('utf-8').splitlines()
for i, z in enumerate(c, 1):
    if 'windows 5858' in z or '3247' in z:
        print('  ', i, z[:260])
print('list there already:', (R / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json').exists())
print('claims beside the watch:', (R / 'CLAIMS_WATCH_MTR_WOMD_FIRST_READ_20261224.txt').exists())
q = R / 'CLAIMS_WATCH_MTR_WOMD_FIRST_READ_20261224.txt'
if q.exists():
    t = q.read_text('utf-8')
    print('  PASS' if 'RESULT: PASS' in t else '  no PASS', 'digest of this very file' if H(W) in t else 'NOT this file')
D = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/deliver_try/D14.md').read_text('utf-8')
print('D14 names the watch digest', H(W) in D, 'the draft digest', H(J) in D, 'the open list', H(O) in D)
print('-- words the watch relies on')
for name, words in (('code/labels41.py', ('future_off_the_grid', 'read_again', 'file_digest', 'file_changed')), ('code/staged_r11.py', ('failure_at', 'word=', "'word'")), ('code/check_records42.py', ('gate %s', 'ACCEPTED')), ('code/prelabel41.py', ("'PRELABEL'", 'whole(', 'put(')), ('code/ledger41.py', ('FIRST_READ_PACE',))):
    for i, z in enumerate((R / name).read_text('utf-8').splitlines(), 1):
        if any(w in z for w in words):
            print('  ', name, i, z.strip()[:230])
