"""CL999A step 0: dispatch receipt and bound-module digests (local copies).

Reads only the named files below. Prints one line per check and a final verdict.
"""
import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(errors='backslashreplace')
T5 = Path('D:/Codex/2026-10-23/task-5')
PREP = T5 / 'cl999_heldout_protected_build_prep'
DISPATCH = PREP / 'DISPATCH_CL999A_APPLY_GLUE.md'
RECEIVED = 'cb57b35877914cb76b92bf69330b59248bd790a3c0403da95605984ed18682dd'
CLAIMS = PREP / 'CLAIMS_DISPATCH_CL999A_APPLY_GLUE_4.txt'
E1 = T5 / 'cl965_heldout7b_apply_entry/exec'
E2 = T5 / 'cl965_heldout7b_apply_entry/exec2'
M = T5 / 'cl949_heldout_v1_1_scripts/exec_r2'
EXPECTED = [
    ('C01', E1 / 'apply_dev_retry.py', 'c66dd89c2e9a207be691789e35ac3a054e0f7b6a505c312189870fa148c0d009'),
    ('C06', E1 / 'SHA256SUMS_CL965.txt', 'd1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f'),
    ('C07', E2 / 'SOURCE_BINDINGS_CL965_STAGE2.txt', 'f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721'),
    ('C08', M / 'prelabel.py', '0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1'),
    ('C09', M / 'displacement.py', '7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6'),
    ('C10', M / 'bands.py', '9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e'),
    ('C11', M / 'postlabel.py', '1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66'),
    ('C12', E1 / 'INTERFACE_CL965.md', '8bed3cd0ee21c884987bfc8680cc65bd4a0160dca485d2b1b88283fb111545c1'),
    ('C21', M / 'INTERFACE.md', 'd079a4fdc2a90978bad9d927de18d1cfe8ad72b475bb354f97b5fb88b1ab41a0'),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    bad = 0
    observed = sha(DISPATCH)
    ok = observed == RECEIVED
    bad += not ok
    print(f'dispatch {observed} received {RECEIVED} {"MATCH" if ok else "MISMATCH"}')
    lines = CLAIMS.read_text(encoding='utf-8').splitlines()
    tail_ok = lines[-1].strip() == 'RESULT: PASS'
    fill_ok = lines[1].strip() == f'draft sha256 after fill: {RECEIVED}'
    bad += not (tail_ok and fill_ok)
    print(f'claims last line {lines[-1]!r} {"PASS" if tail_ok else "FAIL"}; fill digest line {"MATCH" if fill_ok else "MISMATCH"}')
    for tag, path, want in EXPECTED:
        got = sha(path)
        ok = got == want
        bad += not ok
        print(f'{tag} {path.name} {got} {"MATCH" if ok else "MISMATCH " + want}')
    for listing, folder in ((E1 / 'SHA256SUMS_CL965.txt', E1), (E2 / 'SOURCE_BINDINGS_CL965_STAGE2.txt', E2)):
        n = 0
        for line in listing.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            want, name = line.split(maxsplit=1)
            got = sha(folder / name)
            ok = got == want
            bad += not ok
            n += 1
            if not ok:
                print(f'  {listing.name}: {name} {got} MISMATCH {want}')
        print(f'{listing.name}: {n} listed files checked')
    print('STEP0', 'PASS' if bad == 0 else f'FAIL ({bad})')
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    raise SystemExit(main())
