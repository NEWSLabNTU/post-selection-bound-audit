"""Assemble r1/code for the MTR label join: frozen copies by digest, postlabel_analysis with three stated replacements, my scoring package
(64-query ledger reader and loss definitions), and the new entry.  usage: python -B build_join.py OUT_DIR    refuses to overwrite"""
import difflib
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
T5 = H.parent.parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
out = H / sys.argv[1]
if out.exists():
    raise SystemExit('exists')
code, diff = out / 'code', []
SC = H.parent / 'mtr_scoring_20261212/bundle_s06_r2/candidate_01'
COPY = {
    'day_bands.py': (T5 / 'cl965_heldout7b_apply_entry/exec2/day_bands.py', '6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4'),
    'stat_inference.py': (T5 / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py', 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'),
    'ho7b_join_reader.py': (T5 / 'cl999_heldout_protected_build_prep/exec_glue/cl999g/code/ho7b_join_reader.py', 'e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5'),
    'cl131/__init__.py': (T5 / 'cl131_post_seed2_tools/tools/cl131/__init__.py', '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126'),
    'cl131/common.py': (T5 / 'cl131_post_seed2_tools/tools/cl131/common.py', '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'),
    'cl131/cache_build.py': (T5 / 'cl131_post_seed2_tools/tools/cl131/cache_build.py', 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3'),
}
for n in ('invariants', 'semantics', 'speed', 'native_rows'):
    COPY['cl131/%s.py' % n] = (T5 / 'cl131_post_seed2_tools/tools/cl131' / (n + '.py'), None)
for n in ('__init__', 'history', 'ledger', 'packing', 'radii', 'scoring', 'storage'):
    COPY['wfledger/%s.py' % n] = (SC / 'wfledger' / (n + '.py'), None)
KNOWN = {'cl131/invariants.py': 'd63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0', 'cl131/semantics.py': 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289',
         'cl131/speed.py': '795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2', 'cl131/native_rows.py': 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'}
files = {}
for rel, (src, want) in COPY.items():
    b = src.read_bytes()
    want = want or KNOWN.get(rel)
    if want and sha(b) != want:
        raise SystemExit('digest of %s' % src)
    files[rel] = b
pa = (T5 / 'cl965_heldout7b_apply_entry/exec2/postlabel_analysis.py').read_bytes()
if sha(pa) != '37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e':
    raise SystemExit('postlabel_analysis')
t = pa.decode('utf-8')
for a, b in (("DELTA = 3.1852250056378315\n", "DELTA = None                                        # MTR: set once by join_mtr.py from the Delta_MTR lock file\n"),
             ("        if len(menu) != 14 or len(set(menu)) != 14 or selection['action'] not in menu:\n", "        if len(menu) != 31 or len(set(menu)) != 31 or selection['action'] not in menu:\n"),
             ("        label = 'Zero' if ref == 0 else 'Δ'\n", "        label = 'Zero' if ref == 0 else 'Delta_MTR'\n"),
             ("as not separated from {label.lower()}.'", "as not separated from {\"zero\" if ref == 0 else label}.'")):
    if t.count(a) != 1:
        raise SystemExit('replacement %r %d' % (a[:50], t.count(a)))
    t = t.replace(a, b)
files['postlabel_analysis_mtr.py'] = t.encode('utf-8')
diff += difflib.unified_diff(pa.decode('utf-8').splitlines(True), t.splitlines(True), 'postlabel_analysis.py 37b506e8', 'postlabel_analysis_mtr.py')
files['join_mtr.py'] = (H / 'new/join_mtr.py').read_bytes()
for rel, b in files.items():
    (code / rel).parent.mkdir(parents=True, exist_ok=True)
    (code / rel).write_bytes(b)
table = ''.join('%s  %s\n' % (sha(files[r]), r) for r in sorted(files))
(code / 'SHA256SUMS').write_bytes(table.encode())
(out / 'DIFF_vs_autobot.diff').write_bytes(''.join(diff).encode('utf-8'))
print(len(files), 'files', sha(table.encode()), 'SHA256SUMS;', sum(x[0] in '+-' and x[:3] not in ('+++', '---') for x in diff), 'changed lines in postlabel_analysis')
