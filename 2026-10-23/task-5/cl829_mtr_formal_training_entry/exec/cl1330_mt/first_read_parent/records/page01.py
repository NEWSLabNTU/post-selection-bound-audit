"""Does the signed registration page name the two bound programs of the package, and does the signature record name the page?"""
import sys
from hashlib import sha256
from pathlib import Path
Q = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Q / 'code'))
import release41
T5 = Path('D:/Codex/2026-10-23/task-5')
page = (T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md').read_bytes()
sign = (T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md').read_bytes()
h = lambda b: sha256(b).hexdigest()
code = release41.manifest(Q / 'code')
def check(name, seen, want):
    print('ok  ' if seen == want else 'FAIL', name, '| observed', seen, '| expected', want)
check('page', h(page), '6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95')
check('signature record', h(sign), '082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b')
for k in release41.BOUND:
    check('page names ' + k, code[k].encode() in page, True)
check('signature names the page', h(page).encode() in sign, True)
for old in ('projection33.py', 'endpoint34.py'):
    print('     page mentions', old, old.encode() in page)
