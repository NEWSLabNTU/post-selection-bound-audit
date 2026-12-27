"""On the PC: what a step script really carries against the digests of releases CL1058 r4 and CL1063, observed and expected side by side.
compare_packed.py main  STEP_2_SCRIPT STEP_1_SCRIPT STEP_3_SCRIPT     (seed 07's three steps, CL1058 r4 section 2)
compare_packed.py later STEP_LATER_SCRIPT                             (a seed's later segments, CL1063 section 3)
The package is taken out of the script itself (its hex string), not from the files beside it."""
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path

CARD = ('card_step.py', '2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095')
HAND = ('handover.py', '3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2')
WANT = dict(main=[CARD, HAND, ('make_main_release.py', '1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80')],
            later=[CARD, ('later_step.py', '7f0f82bc8d0041e271db50cb61167f16aeea5828738a5d2242f57c76a8933e0c'), HAND,
                   ('make_later_release.py', 'ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a')])
REF = Path(__file__).resolve().parents[1] / 'independent'
WHOLE = [('step '+n,hashlib.sha256((REF/filename).read_bytes()).hexdigest()) for n,filename in [('1','step_1_pause_241.sh'),('3','step_3_resume_241.sh')]]

def sha(b):
    return hashlib.sha256(b).hexdigest()


kind, files = sys.argv[1], [Path(a) for a in sys.argv[2:]]
assert len(files) == dict(main=3, later=1)[kind]
script = files[0].read_bytes()
found = re.findall(rb"fromhex\('([0-9a-f]+)'\)", script)
assert len(found) == 1
with tarfile.open(fileobj=io.BytesIO(bytes.fromhex(found[0].decode()))) as t:
    inside = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
rows = [(n, sha(inside[n]) if n in inside else 'absent', w) for n, w in WANT[kind]] + [(n, sha(f.read_bytes()), w) for (n, w), f in zip(WHOLE, files[1:])]
print('script', files[0].name, sha(script), 'carries', sorted(inside))
bad = 0
for n, seen, want in rows:
    bad += seen != want
    print('%-22s observed %s\n%-22s expected %s  %s' % (n, seen, '', want, 'SAME' if seen == want else 'DIFFERENT'))
print('RESULT', 'PASS' if not bad else 'FAIL', '%d/%d' % (len(rows) - bad, len(rows)))
sys.exit(bool(bad))
