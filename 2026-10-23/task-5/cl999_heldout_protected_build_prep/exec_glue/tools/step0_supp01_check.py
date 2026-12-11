"""CL999A supplement 01 step 0: supplement digest, receipt last line, and every claim C01-C09 recomputed locally.

usage: python -I -B tools/step0_supp01_check.py   (run from anywhere; prints only)
"""
import hashlib
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
PREP = T5 / 'cl999_heldout_protected_build_prep'
SUPP = PREP / 'SUPPLEMENT_01_CL999A.md'
SUPP_SHA = '66e8f4eea71304ed06e79f684a3695f67ce064a0136eef820921743376586e4f'
RECEIPT = PREP / 'CLAIMS_SUPPLEMENT_01_CL999A.txt'
SHA_CLAIMS = [
    ('C01', 'cl965_heldout7b_apply_entry/exec/apply_dev_retry.py', 'c66dd89c2e9a207be691789e35ac3a054e0f7b6a505c312189870fa148c0d009'),
    ('C02', 'cl999_heldout_protected_build_prep/exec_glue/REPORT_CL999A.md', '1dd84eb0d1d4b4da92f09cd69e67e8a2a988ee93c85d67a02b27d63d2183bf8a'),
    ('C03', 'cl999_heldout_protected_build_prep/DISPATCH_CL999A_APPLY_GLUE.md', 'cb57b35877914cb76b92bf69330b59248bd790a3c0403da95605984ed18682dd'),
    ('C04', 'cl999_heldout_protected_build_prep/exec_glue/apply_heldout.py', 'ea55d505a8bd35b7aea3e89001548b50cb76a0b68987cc616719b385ba2e5ed6'),
    ('C07', 'cl997_heldout7b_approval_package/APPROVAL_RECORD_7B_DRAFT_v3.md', '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f'),
    ('C08', 'cl997_heldout7b_approval_package/APPROVAL_RECORD_7B_SIGNED.md', '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a'),
    ('C09', 'cl965_heldout7b_apply_entry/exec2/protected_eligibility.py', 'ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e'),
]
SPEC = 'cl439_heldout_blind_final_fit/out/SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md'
LINE_CLAIMS = [
    ('C05', 98, 'Implement the held-out transform from its pure column functions; no invented folds for new days.'),
    ('C06', 98, 'The CL131 closed-split guard requires an explicitly authorized 7b entry, never a renamed split or a dev unlock.'),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    bad = 0
    got = sha(SUPP)
    print('supplement', got, 'MATCH' if got == SUPP_SHA else 'MISMATCH')
    bad += got != SUPP_SHA
    last = RECEIPT.read_text(encoding='utf-8').strip().splitlines()[-1]
    print('receipt last line', repr(last), 'PASS' if last == 'RESULT: PASS' else 'FAIL')
    bad += last != 'RESULT: PASS'
    fill = f'draft sha256 after fill: {SUPP_SHA}' in RECEIPT.read_text(encoding='utf-8')
    print('receipt fill digest line', 'MATCH' if fill else 'MISSING')
    bad += not fill
    for cid, rel, want in SHA_CLAIMS:
        got = sha(T5 / rel)
        print(cid, rel, got, 'MATCH' if got == want else 'MISMATCH')
        bad += got != want
    lines = (T5 / SPEC).read_text(encoding='utf-8').splitlines()
    for cid, number, text in LINE_CLAIMS:
        line = lines[number - 1]
        ok = text in line
        print(cid, f'{SPEC}:{number}', 'MATCH' if ok else 'MISMATCH', f'(line length {len(line)})')
        if ok:
            print('   ', line[max(0, line.index(text) - 60):line.index(text) + len(text)])
        bad += not ok
    print('STEP0', 'PASS' if not bad else f'FAIL ({bad})')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
