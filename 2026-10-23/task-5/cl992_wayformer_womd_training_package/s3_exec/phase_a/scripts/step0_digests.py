# CL992-S3 phase A step 0: verify the digests of dispatch section 2 and the CLAIMS files.
# Expected values are read by this script from the governing files (dispatch section 2 table,
# supplement, CLAIMS files); nothing is typed here except file names.
# Usage: python -I -B step0_digests.py <T5 root> <output file>
import hashlib, re, sys
from pathlib import Path

T5 = Path(sys.argv[1])
OUT = Path(sys.argv[2])
PKG = T5 / 'cl992_wayformer_womd_training_package'
DISPATCH = PKG / 'DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md'
SUPP = PKG / 'SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md'
S2 = PKG / 'S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md'
# CLAIMS files beside each received file (names observed in the package folder at 16:14)
CLAIMS = {
    DISPATCH: [PKG / 'CLAIMS_DISPATCH_CL992_S3_WOMD_CACHE_BUILD.txt', PKG / 'CLAIMS_DISPATCH_CL992_S3_WOMD_CACHE_BUILD_2.txt'],
    SUPP: [PKG / 'CLAIMS_SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.txt'],
    S2: [PKG / 'CLAIMS_S2_WAYFORMER_WOMD_GPU_FINAL_20261206.txt'],
}
# Digests the owner's handoff message gave for the three received files (copied from the message)
HANDOFF = {
    DISPATCH: 'c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751',
    SUPP: '61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775',
    S2: '2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f',
}

lines = []
def out(s):
    lines.append(s)

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

fails = 0
# 1 received files vs handoff digests
for p, exp in HANDOFF.items():
    obs = sha(p)
    ok = obs == exp
    fails += (not ok)
    out(f'RECEIVED {p.name} observed {obs} expected {exp} (handoff) {"MATCH" if ok else "MISMATCH"}')

# 2 CLAIMS files: last line RESULT: PASS and 'draft sha256 after fill' equal to received bytes
for p, cl in CLAIMS.items():
    obs = sha(p)
    good = []
    for c in cl:
        txt = c.read_text(encoding='utf-8').splitlines()
        last = txt[-1].strip() if txt else ''
        m = [re.search(r'draft sha256 after fill: ([0-9a-f]{64})', t) for t in txt[:5]]
        rec = next((x.group(1) for x in m if x), None)
        target = txt[0] if txt else ''
        tgt_ok = target.rstrip().endswith(p.name)
        verdict = (last == 'RESULT: PASS') and (rec == obs) and tgt_ok
        out(f'CLAIMS {c.name} target_ok={tgt_ok} last_line="{last}" recorded_sha={rec} received_sha={obs} -> {"USABLE" if verdict else "NOT-USABLE"}')
        if verdict:
            good.append(c.name)
    ok = len(good) == 1
    fails += (not ok)
    out(f'CLAIMS-FOR {p.name}: usable={good} expected exactly 1 {"MATCH" if ok else "MISMATCH"}')

# 3 dispatch section 2 table: every row with a T5 path and a full 64-hex digest
txt = DISPATCH.read_text(encoding='utf-8').splitlines()
in_sec = False
rows = 0
for i, t in enumerate(txt, 1):
    if t.startswith('## 2 '):
        in_sec = True
        continue
    if in_sec and t.startswith('## '):
        break
    if not in_sec or not t.startswith('|'):
        continue
    cells = [c.strip() for c in t.strip().strip('|').split('|')]
    if len(cells) < 3:
        continue
    pm = re.search(r'`T5\\([^`]+)`', cells[1])
    hm = re.search(r'`([0-9a-f]{64})`', cells[2])
    if not pm:
        if '142' in cells[1]:
            out(f'SEC2 line {i}: remote file, checked at step 1 on 142: {cells[1]} | {cells[2][:80]}')
        continue
    rel = pm.group(1)
    p = T5 / rel.replace('\\', '/')
    if not hm:
        out(f'SEC2 line {i}: {rel} has no full digest in the table -> MISMATCH')
        fails += 1
        continue
    exp = hm.group(1)
    if not p.exists():
        out(f'SEC2 line {i}: {rel} ABSENT expected {exp} -> MISMATCH')
        fails += 1
        continue
    obs = sha(p)
    ok = obs == exp
    fails += (not ok)
    rows += 1
    out(f'SEC2 line {i}: {rel} observed {obs} expected {exp} {"MATCH" if ok else "MISMATCH"}')

# 4 supplement binds the dispatch digest (C04) and r3 digest (C07); read from its claims block
st = SUPP.read_text(encoding='utf-8')
for cid in ('C04', 'C07', 'C16'):
    m = re.search(rf'^{cid} \| sha \| T5\\(\S+) \| ([0-9a-f]{{64}})$', st, re.M)
    if not m:
        out(f'SUPP {cid}: no sha claim found -> MISMATCH'); fails += 1; continue
    p = T5 / m.group(1).replace('\\', '/')
    obs = sha(p)
    ok = obs == m.group(2)
    fails += (not ok)
    out(f'SUPP {cid} {m.group(1)} observed {obs} expected {m.group(2)} {"MATCH" if ok else "MISMATCH"}')

out(f'SUMMARY sec2_rows_checked={rows} fails={fails}')
out('RESULT: ' + ('PASS' if fails == 0 else 'FAIL'))
OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
sys.stdout.reconfigure(errors='backslashreplace')
print('\n'.join(lines))
