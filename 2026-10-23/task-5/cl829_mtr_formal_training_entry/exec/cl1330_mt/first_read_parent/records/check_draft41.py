"""The draft of the release and the programs. Usage: check_draft41.py <draft.json>
1 no program holds a digest of the signed page or of the signature record; 2 the draft holds them; 3 its list of programs is code/ as it is
now; 4 the entry refuses the draft."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

Q = Path(__file__).resolve().parents[1]
T5 = Q.parents[3]
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
PAGE = T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
SIGN = T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md'
bad = 0


def check(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '| observed', got, '| expected', want)


draft = Path(sys.argv[1]).resolve()
want = [H(PAGE), H(SIGN)]
files = [p for x in ('code', 'rehearsal') for p in (Q / x).rglob('*') if p.is_file()]
check('programs that hold a digest of the page or of the signature, whole or its first 8', [p.name for p in files if any(w[:8].encode() in p.read_bytes() for w in want)], [])
d = json.loads(draft.read_bytes())
check('the draft holds both', [d['registration']['page']['sha256'], d['registration']['signature']['sha256']], want)
listed = {k: v for k, v in d['code'].items()}
check('the digests of the code in the draft are those of code/', listed, {p.relative_to(Q / 'code').as_posix(): H(p) for p in (Q / 'code').rglob('*') if p.is_file()}) if len(listed) < 3 else check(
    'the digests of the code in the draft are those of code/ (%d files)' % len(listed), listed == {p.relative_to(Q / 'code').as_posix(): H(p) for p in (Q / 'code').rglob('*') if p.is_file()}, True)
p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(draft), H(draft), 'check'], capture_output=True, text=True)
said = [json.loads(x) for x in p.stdout.splitlines()]
check('the entry refuses the draft', (p.returncode, said[-1].get('category')), (10, 'open_field'))
print('failed=%d' % bad)
sys.exit(bad > 0)
