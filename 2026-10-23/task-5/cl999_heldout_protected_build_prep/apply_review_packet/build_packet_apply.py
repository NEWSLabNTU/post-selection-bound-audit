"""Build the cross-family review packet for the held-out 7b formal apply run (CL999F).

usage: python3 build_packet_apply.py T5_ROOT OUT_PACKET
Concatenates the listed files (or line ranges) verbatim, each line prefixed with its line number,
under a header naming the path, the range and the file's SHA-256. Prints the packet's SHA-256.
Reads only the files listed below; writes only OUT_PACKET (must not exist).
"""
import hashlib
import sys
from pathlib import Path

ITEMS = [
    # (relative path under T5, first line or None, last line or None)
    ('cl999_heldout_protected_build_prep/WALK_CL999_APPLY_FORMAL_20261208.md', None, None),
    ('cl999_heldout_protected_build_prep/EVIDENCE_CL999_APPLY_FORMAL_20261208.md', None, None),
    ('cl999_heldout_protected_build_prep/DISPATCH_CL999F_APPLY_FORMAL_RUN.md', None, None),
    ('cl999_heldout_protected_build_prep/exec_glue/apply_heldout_r3.py', None, None),
    ('cl999_heldout_protected_build_prep/exec_glue/load_heldout.py', None, None),
    ('cl999_heldout_protected_build_prep/exec_glue/supp04/DIFF_apply_heldout_r2_to_r3.txt', None, None),
    ('cl999_heldout_protected_build_prep/exec_glue/supp04/config/config_ho7b_real.json', None, None),
    ('cl999_heldout_protected_build_prep/exec_glue/supp04/REPORT_CL999A_SUPP04.md', None, None),
    ('cl999_heldout_protected_build_prep/exec_glue/REPORT_CL999A_SUPP01.md', None, None),
    ('cl965_heldout7b_apply_entry/exec/prejoin.py', None, None),
    ('cl965_heldout7b_apply_entry/exec/read_isolation_retry.py', None, None),
    ('cl949_heldout_v1_1_scripts/exec_r2/prelabel.py', None, None),
    ('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md', 83, 121),
    ('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', 159, 166),
    ('cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md', 220, 238),
    ('cl997_heldout7b_approval_package/CRED_7B_ITEMS_03_04_05_11_v2.md', 10, 36),
    ('cl449_heldout_blind_fit_entry/code/cl449/supervisor.py', 340, 365),
    ('cl449_heldout_blind_fit_entry/REPORT_CL449.md', 336, 344),
    ('cl999_heldout_protected_build_prep/OWNER_MESSAGE_2026-12-07_1303.txt', None, None),
]


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    parts = []
    for rel, first, last in ITEMS:
        data = (root / rel).read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        lines = data.decode('utf-8-sig').replace('\r\n', '\n').split('\n')
        if lines and lines[-1] == '':
            lines = lines[:-1]
        lo = first or 1
        hi = last or len(lines)
        span = 'whole file' if first is None else 'lines %d-%d' % (lo, hi)
        parts.append('\n===== FILE %s (%s; sha256 %s) =====\n' % (rel, span, sha))
        parts.extend('%5d  %s' % (i, lines[i - 1]) for i in range(lo, hi + 1))
        print('%s  %s  %s' % (sha, span, rel))
    body = ('\n'.join(parts) + '\n').encode('utf-8')
    with out.open('xb') as handle:
        handle.write(body)
    print('PACKET sha256 %s bytes %d' % (hashlib.sha256(body).hexdigest(), len(body)))


if __name__ == '__main__':
    main()
