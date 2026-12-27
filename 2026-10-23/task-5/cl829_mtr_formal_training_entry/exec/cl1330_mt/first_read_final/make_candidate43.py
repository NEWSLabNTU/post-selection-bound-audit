"""Candidate of the final release of the first read of MTR WOMD: the draft with the two fields of the science lock and the two tolerances filled, nothing
else touched. No digest is typed: the note's digest comes from the order; the note names the signature record and its digest; the record names the lock
file and its digest; each is compared with the bytes on this disk. The two tolerances are read out of three signed or sent texts, which have to agree.
What the lock file pins (draft, programs, list, watch page, signed pages) is compared with the bytes as well. The owner's ruling and the period stay
TO_BE_FILLED, so release41.check still refuses the result. Nothing here releases a read.
Usage: make_candidate43.py <note> <its sha256 out of the order> <new candidate.json> <new list of open fields.txt>"""
import json
import re
import sys
from hashlib import sha256
from pathlib import Path, PurePosixPath

R = Path(__file__).resolve().parent
sys.path.insert(0, str(R / 'code'))
import release41 as r
from store41 import digest, need, read_json, wire

T5 = R.parents[3]
RUN = '/home/thsxw/mtr_womd_first_read_run1'
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
local = lambda p: T5 / p.replace('T5\\', '', 1).replace('\\', '/')


def pinned(page, name=None):
    """The 'sha' lines of a claims block, {file: digest}; with a name the one file of that name."""
    x = {}
    for line in page.read_text('utf-8').split('\n'):
        m = re.fullmatch(r'C\d+ \| sha \| (T5\\[^|]+?) \| ([0-9a-f]{64})', line.strip())
        if m:
            need(x.get(m[1], m[2]) == m[2], 'two_digests_for_one_file')
            x[m[1]] = m[2]
    if name is None:
        return x
    got = [(k, v) for k, v in x.items() if k.rsplit('\\', 1)[1] == name]
    need(len(got) == 1, 'not_named_once')
    return local(got[0][0]), got[0][1]


note, told, out, left = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
need(digest(told) and H(note) == told, 'note')
print('note                ', H(note), 'as the order says: True')
record, pin = pinned(note, 'SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md')
need(H(record) == pin, 'signature_record')
print('signature record    ', H(record), 'as the note says: True')
LOCK = 'SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
lock, pin = pinned(record, LOCK)
need(H(lock) == pin, 'lock')
need(pinned(note, LOCK) == (lock, pin), 'note_and_record_name_another_lock')
print('science lock, signed', H(lock), 'as the signature record says: True; as the note says: True')

held = {k: H(local(k)) == v for k, v in pinned(lock).items()}
print('files the lock pins:', len(held), 'same bytes today:', sum(held.values()), 'changed:', [k for k, v in held.items() if not v])
need(all(held.values()), 'a_pinned_file_changed')

told3 = []
for p, pattern in ((record, r'容差两格 (\S+) 和 ([0-9.e-]+)'), (lock, r'容差两格填 (\S+) 和 ([0-9.e-]+)'), (note, r'容差两格填 (\S+) 和 ([0-9.e-]+)')):
    m = set(re.findall(pattern, p.read_text('utf-8')))
    need(len(m) == 1, 'tolerance_words')
    told3.append([float(v) for v in m.pop()])
    print('tolerances in', p.name, told3[-1])
need(told3[0] == told3[1] == told3[2], 'tolerances_differ')

DRAFT = R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json'
d = read_json(*pinned(lock, DRAFT.name))
need(H(DRAFT) == pinned(lock, DRAFT.name)[1], 'draft')
need(d['science_lock'] == dict(path=r.OPEN, sha256=r.OPEN) and d['science']['tolerance'] == [r.OPEN, r.OPEN], 'fields_not_open')
d['science_lock'] = dict(path=str(PurePosixPath(RUN) / 'signed' / LOCK), sha256=H(lock))
d['science']['tolerance'] = told3[0]
need(str(PurePosixPath(d['registration']['page']['path']).parent) == str(PurePosixPath(d['science_lock']['path']).parent), 'another_folder_than_the_signed_page')


def leaves(x, at=()):
    if isinstance(x, (dict, list)):
        for k, v in (x.items() if isinstance(x, dict) else enumerate(x)):
            yield from leaves(v, at + (str(k),))
    else:
        yield '/'.join(at), x


before, after = dict(leaves(json.loads(DRAFT.read_bytes()))), dict(leaves(d))
changed = [k for k in after if after[k] != before.get(k)]
need(set(before) == set(after) and sorted(changed) == ['science/tolerance/0', 'science/tolerance/1', 'science_lock/path', 'science_lock/sha256'], 'another_field_changed')
for k in changed:
    print('field', k, '|', before[k], '->', after[k])
open_ = [k for k, v in after.items() if v == r.OPEN]
for p, b in ((out, wire(d)), (left, ('\n'.join(open_) + '\n').encode())):
    with open(p, 'xb') as f:
        f.write(b)
print('fields', len(after), 'changed', len(changed), '| still open', len(open_), open_)
print('candidate', H(out), 'from the draft', H(DRAFT))
