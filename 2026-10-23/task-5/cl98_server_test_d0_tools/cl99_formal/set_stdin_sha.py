"""CL v0.99 local helper, from tpack_t8r2/set_stdin_sha.py: write the current stdin SHA of each formal gate into its runner.  The start gate has none until the formal application writes DECISIONS in run_formal.py: then this leaves PENDING and says why.  The stdin holds no runner bytes, so this cannot change the SHA it writes."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_formal as A  # noqa: E402
import run_formal_status as B  # noqa: E402

for gate, name in ((A.GATE, 'run_formal.py'), (B.GATE, 'run_formal_status.py')):
    problems, _, _, s, _ = C.prepare(gate, C.T5)
    if gate is A.GATE and A.decision_problems(A.DECISIONS):
        print(name, 'PENDING: %s' % '; '.join(A.decision_problems(A.DECISIONS)))
        continue
    if problems or not s:
        raise SystemExit(problems)
    p = HERE / name
    src = p.read_bytes().decode('utf-8')
    new, n = re.subn(r"^EXPECTED_STDIN_SHA = '[^']*'", "EXPECTED_STDIN_SHA = '%s'" % s, src, flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
    print(name, s)
