"""Own comparison: imports nothing of the delivery. Draft against candidate leaf by leaf, the four values against the signed texts and real digests, byte form."""
import json, re, hashlib
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5')
R = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'
S = T5 / 'cl_mainline_signatures_20261224'
h = lambda b: hashlib.sha256(b).hexdigest()
def nodup(pairs):
    k = [a for a, _ in pairs]
    assert len(k) == len(set(k)), ('double key', k)
    return dict(pairs)
db, cb = (R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes(), (R / 'RELEASE_CANDIDATE_MTR_WOMD_20261224.json').read_bytes()
d, c = (json.loads(b, object_pairs_hook=nodup) for b in (db, cb))
print('draft', h(db), len(db)); print('candidate', h(cb), len(cb))
def flat(x, at=''):
    if isinstance(x, dict):
        assert x or 0, at
        for k, v in x.items(): yield from flat(v, at + '/' + k)
    elif isinstance(x, list):
        yield at + '#len', len(x)
        for i, v in enumerate(x): yield from flat(v, '%s[%d]' % (at, i))
    else: yield at, (type(x).__name__, x)
fd, fc = dict(flat(d)), dict(flat(c))
print('leaves', len(fd), len(fc), 'only draft', sorted(set(fd) - set(fc)), 'only cand', sorted(set(fc) - set(fd)))
for k in sorted(fc):
    if fd.get(k) != fc[k]: print('CHANGED', k, fd.get(k), '=>', fc[k])
print('open', [k for k, v in fc.items() if v == ('str', 'TO_BE_FILLED')])
print('open in list file', (R / 'RELEASE_CANDIDATE_OPEN_FIELDS_20261224.txt').read_bytes())
canon = (json.dumps(c, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
print('canonical', canon == cb, 'ascii only', all(x < 128 for x in cb), 'CR', cb.count(b'\r'), 'LF', cb.count(b'\n'), 'BOM', cb[:3] == b'\xef\xbb\xbf')
lock = T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
lb, sb, nb = lock.read_bytes(), (S / 'SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md').read_bytes(), (S / 'NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md').read_bytes()
print('note', h(nb), h(nb) == '39ed4367e60888d03531fbe7d28f8e21d7a9bc8bf4876d8364119ec3f3799e90')
print('record', h(sb), h(sb).encode() in nb)
print('lock', h(lb), 'in record', h(lb).encode() in sb, 'in note', h(lb).encode() in nb, 'candidate says the same', c['science_lock']['sha256'] == h(lb), 'name', c['science_lock']['path'].rsplit('/', 1)[1] == lock.name)
for n, b in (('record', sb), ('lock', lb), ('note', nb)):
    print(n, [x for x in b.decode('utf-8').split('\n') if '1e-7' in x and '1e-10' in x and not x.startswith('C')][:3])
print('tolerance', c['science']['tolerance'], c['science']['tolerance'] == [1e-7, 1e-10])
# all code digests against the bytes here and the program list
bad = [k for k, v in c['code'].items() if h((R / 'code' / k).read_bytes()) != v]
here = {p.relative_to(R / 'code').as_posix() for p in (R / 'code').rglob('*') if p.is_file()}
print('code', len(c['code']), 'differ', bad, 'names equal', here == set(c['code']))
pl = json.loads((R / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json').read_bytes())
print('program list', type(pl).__name__, list(pl)[:5] if isinstance(pl, dict) else pl[:2])
def find(x):
    if isinstance(x, dict):
        if x == c['code']: return True
        return any(find(v) for v in x.values())
    if isinstance(x, list): return {tuple(i.values())[:1] for i in x if isinstance(i, dict)} and any(find(v) for v in x)
    return False
print('program list holds the same dictionary', find(pl))
page = (T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md').read_bytes()
sign = (T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md').read_bytes()
print('page', h(page) == c['registration']['page']['sha256'], 'sign', h(sign) == c['registration']['signature']['sha256'], 'page digest in sign', h(page).encode() in sign,
      [c['code'][k].encode() in page for k in ('projection39.py', 'endpoint40.py')])
# against the release of the accepted label-free pass
p = json.loads((R / 'dress/receipts_4/RELEASE.json').read_bytes())
print('label-free release', h((R / 'dress/receipts_4/RELEASE.json').read_bytes()))
for k in sorted(set(p) | set(c)):
    if p.get(k) != c.get(k): print('   differs from the pass:', k, '' if k in ('labels', 'registration', 'access_log', 'owner_ruling') else (p.get(k), '|', c.get(k)))
print('pass period hours', (p['expires_ns'] - p['valid_from_ns']) / 3.6e12)
