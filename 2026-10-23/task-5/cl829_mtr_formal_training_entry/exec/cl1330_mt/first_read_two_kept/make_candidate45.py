"""New candidate of the release of the first read of MTR WOMD, for the programs that keep the choice of S_donor (owner, 2026-12-24 22:42), the gains
of every replacement and the winners of item 12a, and that keep a fault of the supplement from the main table (mainline and owner, 2026-12-25). Out of the accepted
candidate, whose digest is given: the list of programs and the code folder on 241 are new, the two fields of the science lock are open again until the
correction paper is signed, and nothing else is touched. Asked before anything is written: the pass on the real ledgers ran with the programs of the old
candidate; the new list differs from the old one in exactly the files named in CHANGED and has the one of ADDED more; the programs the signed registration page names are the same bytes.
Supersedes make_candidate44.py (kept). Nothing here releases a read; release41.check refuses the result as long as a field is open.
Usage: -B -X utf8 make_candidate45.py <old candidate> <its sha256> <release of the pass on the real ledgers> <new code folder on 241> <new candidate.json> <new program list.json> <new list of open fields.txt>"""
import json
import sys
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parent
sys.path.insert(0, str(R / 'code'))
import release41 as r
from store41 import need, read_json, wire

CHANGED, ADDED = ['SHAPES42.txt', 'check_records42.py', 'joint41.py', 'seed41.py', 'staged_r11.py', 'store41.py'], ['kept43.py']
PAGE = R.parents[3] / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()


def leaves(x, at=()):
    if isinstance(x, (dict, list)):
        for k, v in (x.items() if isinstance(x, dict) else enumerate(x)):
            yield from leaves(v, at + (str(k),))
    else:
        yield '/'.join(at), x


old, free, place, code = read_json(Path(sys.argv[1]), sys.argv[2]), read_json(Path(sys.argv[3])), sys.argv[4], r.manifest(R / 'code')
need(free['kind'] == 'MTR_WOMD_LABEL_FREE_PASS' and free['code'] == old['code'], 'the_pass_ran_with_other_programs')
differ = sorted(k for k in set(code) | set(old['code']) if code.get(k) != old['code'].get(k))
print('programs', len(code), 'against', len(old['code']), '| other bytes', differ)
need(differ == sorted(CHANGED + ADDED) and sorted(set(code) - set(old['code'])) == ADDED and set(old['code']) <= set(code), 'another_program_changed')
need(H(PAGE) == old['registration']['page']['sha256'] and all(code[k].encode() in PAGE.read_bytes() for k in r.BOUND), 'registration')
need(place.startswith('/home/thsxw/') and place.endswith('/code') and place != old['code_root'], 'code_folder')
new = json.loads(wire(old))
new.update(code=code, code_root=place, science_lock=dict(path=r.OPEN, sha256=r.OPEN))
a, b = dict(leaves(old)), dict(leaves(new))
changed = sorted(k for k in b if a.get(k) != b[k])
need(set(b) - set(a) == {'code/' + k for k in ADDED} and set(a) <= set(b) and changed == sorted(['code/' + k for k in CHANGED + ADDED] + ['code_root', 'science_lock/path', 'science_lock/sha256']), 'another_field_changed')
for k in changed:
    print('field', k, '|', a.get(k, 'not there'), '->', b[k])
open_ = [k for k, v in b.items() if v == r.OPEN]
for p, x in zip(sys.argv[5:8], (wire(new), wire(code), ('\n'.join(open_) + '\n').encode())):
    with open(p, 'xb') as f:
        f.write(x)
print('fields', len(b), 'changed', len(changed), '| still open', len(open_), open_)
print('candidate', H(sys.argv[5]), 'from', sys.argv[2])
print('program list', H(sys.argv[6]), 'was', sha256(wire(old['code'])).hexdigest(), '|', len(code), 'files')
