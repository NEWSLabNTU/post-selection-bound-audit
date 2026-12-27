"""Which start the period binds, asked of the real release41.check on a small stand-in of the server: period over, with and without ACCESS_20261006 under a root of this release. Also which pins of the lock hold today."""
import hashlib, json, re, sys
from pathlib import Path, PurePosixPath
HERE = Path(__file__).resolve().parent
T5 = Path('D:/Codex/2026-10-23/task-5')
R = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'
sys.path.insert(0, str(R / 'code'))
import release41 as r, store41
rel = (R / 'candidate/made_up/MADE_UP_RELEASE.json').read_bytes()
d, pin = json.loads(rel), hashlib.sha256(rel).hexdigest()
named = {}
def pairs(x):
    if isinstance(x, dict):
        if set(x) == {'path', 'sha256'}: named[x['path']] = x['sha256']
        if 'root' in x and 'pins' in x: named.update({x['root'] + '/' + k: v for k, v in x['pins'].items()})
        for v in x.values(): pairs(v)
pairs(d)
named.update({d['code_root'] + '/' + k: v for k, v in d['code'].items()})
named[d['interpreter']['path']] = d['interpreter']['sha256']
ROOT = d['root']
docs = {d['registration'][k]['path']: p.read_bytes() for k, p in (('page', T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'), ('signature', T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md'))}
class P(PurePosixPath):
    def resolve(self, strict=False): return self
    def is_file(self): return True
    def is_dir(self): return True
    def read_bytes(self): return docs[str(self)]
class OS:
    path = None
have = set()
class path_:
    lexists = staticmethod(lambda p: str(p) in have)
class os_:
    path = path_
    walk = None
r.os, r.Path, r.POSIX = os_, P, True
r.hashed = lambda p: pin if str(p) == ROOT + '/admin/RELEASE.json' else named[str(p)]
r.tree = lambda b: set(d['code'])
r.private = lambda p: p
r.versions = lambda: (d['interpreter']['python'], d['interpreter']['numpy'])
r.read_json = lambda p, e: json.loads(rel)
def ask(now):
    try: return 'ACCEPTED ' + r.check('x', pin, now_ns=now, code_root=P(d['code_root']), host=d['host'], uid=d['uid'], interpreter=P(d['interpreter']['path'])).mode
    except store41.Refused as e: return 'refused ' + str(e)
A, B = d['valid_from_ns'], d['expires_ns']
for what, files in (('no root yet: check, prelabel', ()), ('root there, no ACCESS_06: prelabel, its children, 06', (ROOT,)), ('ACCESS_06 there: 06 closed, 07, 08, joint', (ROOT, ROOT + '/admin/ACCESS_20261006.jsonl'))):
    have.clear(); have.update(files)
    print('%-56s before %s | inside %s | after %s' % (what, ask(A - 1), ask(A), ask(B)))
lock = (T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md').read_text('utf-8')
for m in re.finditer(r'^(C\d+) \| sha \| T5\\(\S+) \| ([0-9a-f]{64})$', lock, re.M):
    p = T5 / m[2].replace('\\', '/')
    if 'first_read_final' in m[2]: print(m[1], p.name, hashlib.sha256(p.read_bytes()).hexdigest() == m[3])
print('hours left after the pass', 72 - 33394.9 / 3600)
