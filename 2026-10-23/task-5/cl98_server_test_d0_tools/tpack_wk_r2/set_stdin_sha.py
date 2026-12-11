"""CL v0.98 WK local helper: write the current stdin SHA of each gate into its runner.  The stdin holds no runner bytes, so this cannot change the SHA it writes.  Any problem in a gate's step 2 leaves its runner as it is."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_rb  # noqa: E402
import run_rb_status  # noqa: E402
import run_wk  # noqa: E402
import run_wk_status  # noqa: E402

for module, name in ((run_rb, 'run_rb.py'), (run_rb_status, 'run_rb_status.py'), (run_wk, 'run_wk.py'), (run_wk_status, 'run_wk_status.py')):
    problems, _, _, s, _ = C.prepare(module.GATE, C.T5)
    if problems or not s:
        raise SystemExit('%s: %s' % (name, problems))
    p = HERE / name
    src = p.read_bytes().decode('utf-8')
    new, n = re.subn(r"^EXPECTED_STDIN_SHA = '[^']*'", "EXPECTED_STDIN_SHA = '%s'" % s, src, flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
    print(name, s)
