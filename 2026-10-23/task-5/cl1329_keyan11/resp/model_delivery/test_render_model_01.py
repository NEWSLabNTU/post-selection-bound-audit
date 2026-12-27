"""Own test of render_model_tables_01.py (research 11, 2026-12-25; PC only).  Run from T5.
R1 claims mode on the NDPNet inputs (the delivered NDPNet summary 2acf3cb6... with its 'model' field set to AutoBot, in
   a scratch copy; the NDPNet count output) with first claim 101: TABLES equals the delivered
   ndp_delivery\\TABLES_NDPNET_20261225.md byte for byte, FLAT equals FLAT_NDPNET_20261225.txt, and the claims equal
   CLAIMS_TABLES_NDPNET_20261225.txt with the flat file name changed.
R2 owner mode on the same scratch summary relabelled DenseTNT: the run prints only the OWNER_ONLY line; the file has no
   claim tag, has sections 1-7 and no section 8; folder and file pass owner_only.private.
R3 owner mode refuses an existing output folder.
Scratch folder: resp\\model_delivery\\test_render_01 (new)."""
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HERE = Path(__file__).resolve().parent
ND = HERE.parent / 'ndp_delivery'
PY = sys.executable
R = HERE / 'render_model_tables_01.py'
W = HERE / 'test_render_01'
sha = lambda b: hashlib.sha256(b).hexdigest()
res = []
W.mkdir()
src = json.loads((ND / 'summary_ndpnet_20261225.json').read_bytes())
assert sha((ND / 'summary_ndpnet_20261225.json').read_bytes()) == '2acf3cb63d4069daaeaa926fff36b0ffd270d23e6f3c4d2ba5b903383dfed8fa'
for m in ('AutoBot', 'DenseTNT'):
    d = dict(src, model=m)
    (W / ('s_%s.json' % m)).write_bytes(json.dumps(d).encode())
counts = HERE.parent / 'l241' / 'resp_ndp_count_01_call01.txt'
s_ab = W / 's_AutoBot.json'
p = subprocess.run([PY, '-I', '-B', str(R), 'claims', 'AutoBot', str(s_ab), sha(s_ab.read_bytes()), str(counts), '101',
                    str(W / 'ab')], capture_output=True, cwd=str(T5))
ok = p.returncode == 0
if ok:
    t_new = (W / 'ab' / 'TABLES_AUTOBOT_20261225.md').read_bytes()
    f_new = (W / 'ab' / 'FLAT_AUTOBOT_20261225.txt').read_bytes()
    c_new = (W / 'ab' / 'CLAIMS_TABLES_AUTOBOT_20261225.txt').read_bytes().decode('utf-8')
    c_old = (ND / 'CLAIMS_TABLES_NDPNET_20261225.txt').read_bytes().decode('utf-8')
    c_old = c_old.replace('T5\\cl1329_keyan11\\resp\\ndp_delivery\\FLAT_NDPNET_20261225.txt',
                          'T5\\cl1329_keyan11\\resp\\model_delivery\\test_render_01\\ab\\FLAT_AUTOBOT_20261225.txt')
    ok = (t_new == (ND / 'TABLES_NDPNET_20261225.md').read_bytes() and f_new == (ND / 'FLAT_NDPNET_20261225.txt').read_bytes()
          and c_new == c_old)
res.append(('R1 claims mode reproduces the NDPNet delivery tables, flat file and claims', ok,
            p.stdout.decode()[-300:] + p.stderr.decode()[-300:]))
s_dt = W / 's_DenseTNT.json'
p = subprocess.run([PY, '-I', '-B', str(R), 'owner', 'DenseTNT', str(s_dt), sha(s_dt.read_bytes()), '-', '0',
                    str(W / 'dt_owner')], capture_output=True, cwd=str(T5))
out = p.stdout.decode().strip().splitlines()
ok = p.returncode == 0 and len(out) == 1 and out[0].startswith('OWNER_ONLY TABLES_DENSETNT_20261225.md ')
if ok:
    b = (W / 'dt_owner' / 'TABLES_DENSETNT_20261225.md').read_bytes().decode('utf-8')
    spec = importlib.util.spec_from_file_location('t_acl', T5 / 'cl1330_keyan10/t1/exit_custody/owner_only.py')
    acl = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(acl)
    try:
        acl.private(W / 'dt_owner', True)
        acl.private(W / 'dt_owner' / 'TABLES_DENSETNT_20261225.md', False)
        private = True
    except Exception:
        private = False
    ok = ('[C' not in b and all(('### %d.' % i) in b for i in range(1, 8)) and '### 8.' not in b and private)
res.append(('R2 owner mode: one line printed, no tags, sections 1-7, owner-only', ok, '\n'.join(out)[-300:] +
            p.stderr.decode()[-300:]))
p = subprocess.run([PY, '-I', '-B', str(R), 'owner', 'DenseTNT', str(s_dt), sha(s_dt.read_bytes()), '-', '0',
                    str(W / 'dt_owner')], capture_output=True, cwd=str(T5))
res.append(('R3 owner mode refuses an existing folder', p.returncode != 0 and b'HOLD out exists' in p.stdout + p.stderr,
            (p.stdout + p.stderr).decode()[-200:]))
for name, ok, info in res:
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)
print('TEST_RESULT', 'PASS' if all(ok for _, ok, _ in res) else 'FAIL', len(res))
