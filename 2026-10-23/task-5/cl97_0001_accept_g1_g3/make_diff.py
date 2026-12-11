"""CL v0.97: write DIFF_from_cl96_fix1.diff: the library and the runner core against the CL96 fix1 originals they were copied from (both only read)."""
import difflib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CL96 = HERE.parent / 'cl96_g2_preflight_tool'
out = []
for old, new in (('remote_g2_preflight_fix1.py', 'remote_lib_cl97.py'), ('run_g2_preflight_fix1.py', 'runner_common_cl97.py')):
    a = (CL96 / old).read_bytes().decode('utf-8').splitlines(keepends=True)
    b = (HERE / new).read_bytes().decode('utf-8').splitlines(keepends=True)
    out.extend(difflib.unified_diff(a, b, 'cl96_g2_preflight_tool/' + old, 'cl97_0001_accept_g1_g3/' + new, n=2))
(HERE / 'DIFF_from_cl96_fix1.diff').write_bytes(''.join(out).encode('utf-8'))
print(len(out))
