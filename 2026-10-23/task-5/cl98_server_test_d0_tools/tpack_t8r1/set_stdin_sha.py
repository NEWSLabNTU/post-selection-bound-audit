"""CL v0.98 local helper: write the current stdin SHA of each T8 gate into its runner.  The status gate has one now.  The start gate has one only when T8_ROOTS_FINAL.json exists; without it this leaves PENDING in place and says so.  The stdin holds no runner bytes, so this cannot change the SHA it writes."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t8 as A  # noqa: E402
import run_t8_status as B  # noqa: E402

for gate, name in ((A.GATE, 'run_t8.py'), (B.GATE, 'run_t8_status.py')):
    problems, _, _, s, _ = C.prepare(gate, C.T5)
    if gate is A.GATE and not (HERE / A.ROOTS_FINAL).is_file():
        print(name, 'PENDING: %s does not exist yet' % A.ROOTS_FINAL)
        continue
    if problems or not s:
        raise SystemExit(problems)
    p = HERE / name
    src = p.read_bytes().decode('utf-8')
    new, n = re.subn(r"^EXPECTED_STDIN_SHA = '[^']*'", "EXPECTED_STDIN_SHA = '%s'" % s, src, flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
    print(name, s)
