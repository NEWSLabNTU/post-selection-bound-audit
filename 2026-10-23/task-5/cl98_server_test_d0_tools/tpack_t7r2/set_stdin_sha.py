"""CL v0.98 local helper: write the current stdin SHA of each t7 gate into its runner, once the remote files and the payload inputs are final.  The stdin holds no runner bytes, so this cannot change the SHA it writes."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t7 as A  # noqa: E402
import run_t7_status as B  # noqa: E402
import run_t7_stop_old as D  # noqa: E402

for gate, name in ((A.GATE, 'run_t7.py'), (B.GATE, 'run_t7_status.py'), (D.GATE, 'run_t7_stop_old.py')):
    problems, _, _, s, _ = C.prepare(gate, C.T5)
    if problems or not s:
        raise SystemExit(problems)
    p = HERE / name
    src = p.read_bytes().decode('utf-8')
    new, n = re.subn(r"^EXPECTED_STDIN_SHA = '[^']*'", "EXPECTED_STDIN_SHA = '%s'" % s, src, flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
    print(name, s)
