"""Assemble OUT/code for the MTR apply step: CL965 / CL999A modules by digest (handoff.py with one stated replacement), the blind fit's frozen
cores, the MTR ledger reader, and the new files.  usage: python -B tools/build_apply.py OUT_DIR      refuses to overwrite"""
import difflib
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
T5 = H.parent.parent.parent
BF = H.parent / 'mtr_blindfit_20261212/r3/code'
sha = lambda b: hashlib.sha256(b).hexdigest()
out = H / sys.argv[1]
if out.exists():
    raise SystemExit('exists')
raw = (BF.parent / 'SHA256SUMS.txt').read_bytes()
if sha(raw) != '681dc7efcd35c90aea42c31207939f7e771e13d79e33d2f13ad8bd14cc2e5eb9':
    raise SystemExit('blind-fit package')
table = dict(reversed(line.split('  ', 1)) for line in raw.decode().splitlines())
COPY = {n: (T5 / 'cl965_heldout7b_apply_entry/exec' / n, d) for n, d in (
    ('actions.py', '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4'),
    ('handoff.py', '0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978'),
    ('first_round_refs.py', 'a70bbb59888034f92080c986fdea61a15240790fdce65c0dfd51397224c8155b'),
    ('read_isolation_retry.py', '3a4cc47728de39d0a45169882d4fb46a4632d3028baf03f7c0e7aa806b2a1c2e'))}
COPY['load_heldout.py'] = (T5 / 'cl999_heldout_protected_build_prep/exec_glue/load_heldout.py', '04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300')
for n in ('cl240_core', 'cl243_core', 'cl244_core', 'cl247_core', 'cl248_core', 'cl253_core', 'cl259_core'):
    COPY[n + '.py'] = (BF / 'frozen/cl259' / (n + '.py'), table['frozen/cl259/%s.py' % n])
for n in ('__init__', 'core', 'features_v1'):
    COPY['cl162/%s.py' % n] = (BF / 'frozen/cl162v12/cl162' / (n + '.py'), table['frozen/cl162v12/cl162/%s.py' % n])
for n in ('__init__', 'history', 'ledger', 'storage'):
    COPY['wfledger/%s.py' % n] = (BF / 'frozen/wfledger/wfledger' / (n + '.py'), table['frozen/wfledger/wfledger/%s.py' % n])
for n in ('__init__', 'inputs'):
    COPY['cl449/%s.py' % n] = (BF / 'cl449' / (n + '.py'), table['cl449/%s.py' % n])
files = {}
for rel, (src, want) in COPY.items():
    files[rel] = src.read_bytes()
    if sha(files[rel]) != want:
        raise SystemExit('digest of %s' % src)
old = files['handoff.py'].decode('utf-8')
a, b = "    for key in ('filename', 'sha256'):\n", "    for key in ('run_id', 'sha256'):                    # MTR handoffs name the run; AutoBot's named the checkpoint file\n"
if old.count(a) != 1:
    raise SystemExit('handoff replacement')
files['handoff.py'] = old.replace(a, b).encode('utf-8')
diff = ''.join(difflib.unified_diff(old.splitlines(True), files['handoff.py'].decode('utf-8').splitlines(True), 'cl965/handoff.py 0f01d7a8', 'handoff.py'))
cuts = files['actions.py'].decode('utf-8')
if cuts.count('np.searchsorted([26, 52], excess') != 1:
    raise SystemExit('actions replacement')
files['actions.py'] = cuts.replace('np.searchsorted([26, 52], excess', 'np.searchsorted([19, 44], excess').encode('utf-8')      # dev terciles of positive L at 31 slots
diff += ''.join(difflib.unified_diff(cuts.splitlines(True), files['actions.py'].decode('utf-8').splitlines(True), 'cl965/actions.py 32d8f449', 'actions.py'))
for n in ('mtr_apply.py', 'mtr_windows.py', 'make_identity_index.py', 'make_reference_record.py'):
    files[n] = (H / 'new' / {'mtr_apply.py': 'mtr_apply_r2.py'}.get(n, n)).read_bytes()
for rel, data in files.items():
    (out / 'code' / rel).parent.mkdir(parents=True, exist_ok=True)
    (out / 'code' / rel).write_bytes(data)
sums = ''.join('%s  %s\n' % (sha(files[r]), r) for r in sorted(files))
(out / 'code/SHA256SUMS').write_bytes(sums.encode())
(out / 'DIFF_vs_cl965.diff').write_bytes(diff.encode('utf-8'))
print(len(files), 'files; SHA256SUMS', sha(sums.encode()))
print(diff)
