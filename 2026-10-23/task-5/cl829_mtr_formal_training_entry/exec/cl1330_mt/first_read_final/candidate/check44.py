"""Made by the session that checked the delivery (final_check_draft/check_a.py), with the two tolerance fields added."""
"""Reads only. The real release41.check() is run on the candidate with its last four fields filled by fill_ruling44.py from a made-up ruling, on a
stand-in of the server. Read here byte for byte: the 80 programs, the page, the signature, the lock, the made-up ruling. Only assumed: the digests of the 52
files listed; that files and folders are there, are no links and have the right owner and rights; host, user, interpreter, versions; that the code folder on
241 holds the 80 files and nothing else; that the run folder was never used. 'Now' is one hour after the start of the period, not the clock. Then the same
with the candidate as it is and with single changes, which must be refused."""
import copy
import json
import os
import sys
from hashlib import sha256
from pathlib import Path, PurePosixPath

R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
T5 = R.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(R / 'code'))
import release41 as r
import store41

DRAFT = R / 'RELEASE_CANDIDATE_MTR_WOMD_20261224.json'
FILLED, RULING = (Path(x) for x in sys.argv[1:3])       # what fill_ruling44.py wrote from a made-up ruling, and that ruling
raw = DRAFT.read_bytes()
draft = json.loads(raw)
print('draft sha256', sha256(raw).hexdigest(), 'bytes', len(raw))
print('canonical wire form:', store41.wire(draft) == raw)
manifest = r.manifest(R / 'code')                        # with the true Path, before it is replaced
print('code files here', len(manifest), 'in the draft', len(draft['code']), 'equal byte for byte:', manifest == draft['code'])
PAGE = T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
SIGN = T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md'
CODE = draft['code_root']
LOCK = T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
LOCAL = {draft['science_lock']['path']: LOCK, json.loads(FILLED.read_bytes())['owner_ruling']['path']: RULING, draft['registration']['page']['path']: PAGE, draft['registration']['signature']['path']: SIGN}
for k in manifest:
    LOCAL[CODE + '/' + k] = R / 'code' / k
RUN = '/home/thsxw/mtr_womd_first_read_run1'
SPARE = '/mnt/evo/thsxw/mtr_womd_first_read_run1_spare'

asked = dict(evaluated=[], assumed_there=[], assumed_digest=[], assumed_private=[])


class P(PurePosixPath):
    def resolve(self, strict=False):
        asked['assumed_there'].append(str(self))
        return self

    def is_file(self):
        return True

    def is_dir(self):
        return True

    def read_bytes(self):
        return LOCAL[str(self)].read_bytes()


pins = {}


def hashed(p):
    s = str(p)
    if s in LOCAL:
        asked['evaluated'].append(s)
        return sha256(LOCAL[s].read_bytes()).hexdigest()
    asked['assumed_digest'].append(s)
    return pins[s]


def tree(base):
    assert str(base) == CODE
    return set(manifest)


def read_json(path, expected):
    b = path.data
    store41.need(store41.sha(b) == expected, 'digest')
    x = json.loads(b)
    store41.need(store41.wire(x) == b, 'canonical')
    return x


class Doc(P):
    pass


r.Path, r.POSIX, r.hashed, r.tree, r.read_json = P, True, hashed, tree, read_json
r.private = lambda p: asked['assumed_private'].append(str(p)) or p
r.versions = lambda: ('3.10.22', '2.2.6')                # what the label-free pass ran with; it was accepted there
EXE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
FROM, TO = (json.loads(FILLED.read_bytes())[k] for k in ('valid_from_ns', 'expires_ns'))
NOW = FROM + 3600 * 10 ** 9


def fill(d):
    d = copy.deepcopy(d)
    d.update(valid_from_ns=NOW - 10 ** 12, expires_ns=NOW + 2 * 86400 * 10 ** 9)
    d['science']['tolerance'] = [1e-7, 1e-10]             # the two fields left open by the unit of the N6 threshold: the dispatched values as a try
    d['science_lock'] = dict(path=RUN + '/signed/SCIENCE_LOCK_LIFTED.md', sha256=sha256(b'lock').hexdigest())
    d['owner_ruling'] = dict(path=RUN + '/signed/OWNER_RULING.txt', sha256=sha256(b'ruling').hexdigest())
    return d


def pairs(x, base=None):
    if isinstance(x, dict):
        if set(x) == {'path', 'sha256'}:
            pins[x['path']] = x['sha256']
        if 'root' in x and 'pins' in x:
            for k, v in x['pins'].items():
                pins[x['root'] + '/' + k] = v
        for v in x.values():
            pairs(v)


def run(d, **at):
    for v in asked.values():
        v.clear()
    pins.clear()
    pairs(d)
    pins[EXE] = d['interpreter']['sha256']
    b = store41.wire(d)
    f = Doc(RUN + '/RELEASE.json')
    f.data = b
    kw = dict(now_ns=NOW, code_root=P(CODE), host='newslab-server-241', uid=1000090, interpreter=P(EXE))
    kw.update(at)
    try:
        # check() makes Path(path) anew: hand over an object whose class keeps the bytes
        r.Path = lambda *a: f if len(a) == 1 and a[0] is f else P(*a)
        x = r.check(f, store41.sha(b), **kw)
        return 'ACCEPTED mode %s free %s' % (x.mode, x.free)
    except store41.Refused as e:
        return 'refused: ' + str(e)


full = json.loads(FILLED.read_bytes())
print('\nfilled by fill_ruling44.py with a made-up ruling ->', run(full))
print('evaluated with the bytes on this PC:', len(asked['evaluated']), '(80 code files + page + signature + lock + made-up ruling = 84)')
print('hours of the period:', (TO - FROM) / 3.6e12)
for name, at in (('one ns before it', FROM - 1), ('its first ns', FROM), ('its last ns', TO - 1), ('the ns it ends', TO)):
    print('   at %-16s %s' % (name, run(full, now_ns=at)))
run(full)
nc = sorted(set(asked['assumed_digest']))
print('digest NOT EVALUATED here, only assumed: %d' % len(nc))
for x in nc:
    print('   ', x)
print('mode 0700, owner, no link, asked for (assumed):', asked['assumed_private'])
print('existence asked for (assumed):')
for x in sorted(set(asked['assumed_there'])):
    if not x.startswith(CODE + '/'):
        print('   ', x)

print('\nthe candidate as it is ->', run(draft))


def change(name, word, f, **at):
    d = copy.deepcopy(full)
    f(d)
    got = run(d, **at)
    print('%-6s %-62s %s (expected %s)' % ('ok' if got == word else 'LOOK', name, got, word))


change('lock digest changed', 'refused: file_digest', lambda d: d['science_lock'].update(sha256='ab' * 32))
change('ruling digest changed', 'refused: file_digest', lambda d: d['owner_ruling'].update(sha256='ab' * 32))
change('one of the open fields open again', 'refused: open_field', lambda d: d['science_lock'].update(path='TO_BE_FILLED'))
change('valid_from as text', 'refused: period', lambda d: d.update(valid_from_ns='2026-12-25'))
change('expired', 'refused: not_valid_now', lambda d: None, now_ns=NOW + 3 * 86400 * 10 ** 9)
change('another code folder', 'refused: code_root', lambda d: d.update(code_root='/home/thsxw/mtr_womd_first_read_1/code'))
change('a windows path for the code', 'refused: path_form', lambda d: d.update(code_root='C:/x/home/thsxw/mtr_womd_first_read_4/code'))
change('cv_rule of Wayformer', 'refused: science', lambda d: d['science'].update(cv_rule='last_two_valid'))
change('one word of the order paragraph', 'refused: order_control', lambda d: d.update(order_control=d['order_control'] + ' '))
change('07 C with a READBACK pin', 'refused: readback', lambda d: d['ledgers']['20261007']['C']['pins'].update({'READBACK.json': 'ab' * 32}))
change('label digest changed', 'refused: labels', lambda d: d['labels']['annotations'].update(sha256='ab' * 32))
change('one code digest changed', 'refused: code_digest', lambda d: d['code'].update({'seed41.py': 'ab' * 32}))
change('page digest changed', 'refused: file_digest', lambda d: d['registration']['page'].update(sha256='ab' * 32))
change('counts', 'refused: counts', lambda d: d.update(counts=[5858, 3150786, 148467]))
change('another host', 'refused: host', lambda d: None, host='newslab-server139')

print('\nthe template and the draft: keys', sorted(draft) == sorted(r.TEMPLATE()), '| fixed values as in the template:',
      {k: draft[k] == r.TEMPLATE()[k] for k in ('kind', 'version', 'mode', 'status', 'attempt', 'host', 'uid', 'seeds', 'counts', 'order_control', 'conditions', 'disclosures')})


def shape(x):
    return {k: shape(v) for k, v in x.items()} if isinstance(x, dict) else 0


a, b = shape(draft), shape(r.TEMPLATE())
print('same keys at every depth outside code and labels:', {k: v for k, v in a.items() if k not in ('code', 'labels')} == {k: v for k, v in b.items() if k not in ('code', 'labels')})
open_, places = [], []


def walk(x, at):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, at + [k])
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, at + [str(i)])
    else:
        if x == 'TO_BE_FILLED':
            open_.append('/'.join(at))
        if isinstance(x, str) and ('/' in x or '\\' in x):
            places.append(('/'.join(at), x))


walk(draft, [])
listed = (R / 'RELEASE_CANDIDATE_OPEN_FIELDS_20261224.txt').read_text('utf-8').split()
print('open fields', open_, '| the list says the same:', sorted(open_) == sorted(listed), len(listed))
odd = [(k, v) for k, v in places if k not in ('access_log/path', 'access_log/instruction') and not k.startswith('conditions') and not (v.startswith(('/home/thsxw/', '/mnt/evo/thsxw/')) and '\\' not in v and ':' not in v and '//' not in v and '..' not in v and v == v.strip() and not v.endswith('/'))]
print('texts with a slash', len(places), '; not a plain Linux path below /home/thsxw or /mnt/evo/thsxw:', odd)
print('old run name anywhere in the draft:', b'mtr_womd_first_read_1' in raw, '| run1 count', raw.count(b'mtr_womd_first_read_run1'))
print('digests: 64 hex, all', all(store41.digest(v) for v in draft['code'].values()))
