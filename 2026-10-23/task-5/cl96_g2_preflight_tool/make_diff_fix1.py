"""CL v0.96 fix1: DIFF_fix0_to_fix1.diff, the fix1 tool files against what they replace (kept as they were), and
DIFF_fix1_from_cl90_fix2.diff, the fix1 tool files against their CL v0.90 fix2 base.  Reads only; writes only those two files."""
import difflib
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
TO_FIX0 = (('remote_g2_preflight.py', 'remote_g2_preflight_fix1.py'), ('run_g2_preflight.py', 'run_g2_preflight_fix1.py'), ('READ_LIST_CL96.md', 'READ_LIST_CL96_fix1.md'),
           ('tests/test_remote_g2.py', 'tests/test_remote_g2_fix1.py'), ('tests/test_run_g2.py', 'tests/test_run_g2_fix1.py'), ('tests/mutation_check.py', 'tests/mutation_check_fix1.py'))
TO_CL90 = (('cl90_c2r_0001_readonly_check/remote_c2r_0001_readonly_fix2.py', 'cl96_g2_preflight_tool/remote_g2_preflight_fix1.py'),
           ('cl90_c2r_0001_readonly_check/run_c2r_0001_readonly_fix2.py', 'cl96_g2_preflight_tool/run_g2_preflight_fix1.py'))


def lines(path):
    return path.read_text(encoding='utf-8').splitlines(keepends=True)


def main():
    chunks = []
    for old, new in TO_FIX0:
        chunks.extend(difflib.unified_diff(lines(HERE / old), lines(HERE / new), old, new, n=2))
    (HERE / 'DIFF_fix0_to_fix1.diff').write_bytes(''.join(chunks).encode('utf-8'))
    chunks = []
    for old, new in TO_CL90:
        chunks.extend(difflib.unified_diff(lines(T5 / old), lines(T5 / new), old, new, n=2))
    (HERE / 'DIFF_fix1_from_cl90_fix2.diff').write_bytes(''.join(chunks).encode('utf-8'))


if __name__ == '__main__':
    main()
