"""The resume entry: the 17 accepted entry files as installed on 142 (entry_bound_142, fetched read-only) with one block added to mtr_runtime.py, taken byte for byte from the file that
ran the 241 WOMD resumes (nas_switch_20261205/retry/mtr_runtime.py 272b2b2b...).  Writes entry_resume/ and facts/ENTRY_RESUME_SHA256.json.
Needed because the 07/08 registrations list only a0001 and their digest is part of the scientific binding: without the block the entry
refuses every later attempt, and adding the attempt to the registration itself would change the binding."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
EX = HERE.parent
DONOR = EX / 'formal_training_241_20261202/evo_preparation/gpu1_queue_20261204/nas_switch_20261205/retry/mtr_runtime.py'


def sha(b):
    return hashlib.sha256(b).hexdigest()


cfg = json.loads((EX / 'nuplan_mig08_acceptance_20261206/configs/r2/MTR_NUPLAN_S20261008_CANDIDATE.json').read_bytes())
want = cfg['fields']['entry_code_sha256']['value']
donor = DONOR.read_bytes()
assert sha(donor) == '272b2b2ba1197093ecde28139e8d28e42f7f011024e0af8cc3dfa759eb995b5f'
head, tail = b"    if flow == 'resume':\n        restart_record = ", b"        registration = continuation\n"
start = donor.index(head)
block = donor[start:donor.index(tail, start) + len(tail)]
assert donor.count(head) == 1 and block.count(b'\n') == 10, block
anchor = b"    registration = json.loads(bound(options['registration']).read_bytes())\n"
(HERE / 'entry_resume').mkdir(exist_ok=True)
(HERE / 'facts').mkdir(exist_ok=True)
out = {}
for name, digest in want.items():
    raw = (HERE / 'entry_bound_142' / name).read_bytes()
    assert sha(raw) == digest, name
    if name == 'mtr_runtime.py':
        assert raw.count(anchor) == 1 and donor.count(anchor + block) == 1
        raw = raw.replace(anchor, anchor + block)
    with (HERE / 'entry_resume' / name).open('xb') as h:
        h.write(raw)
    out[name] = sha(raw)
(HERE / 'facts/ENTRY_RESUME_SHA256.json').write_bytes((json.dumps(out, indent=1, sort_keys=True) + '\n').encode())
print('files', len(out), 'changed', [n for n in out if out[n] != want[n]], out['mtr_runtime.py'])
