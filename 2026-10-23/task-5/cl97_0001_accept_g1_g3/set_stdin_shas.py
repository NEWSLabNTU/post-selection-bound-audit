"""CL v0.97 local helper: write the current stdin SHA of each gate into its runner, once the remote files are final.  The stdin holds no runner bytes, so this cannot change the SHA it writes."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import runner_common_cl97 as C  # noqa: E402
import run_g1_deploy as A  # noqa: E402
import run_g3a_start as B  # noqa: E402
import run_g3b_read as D  # noqa: E402

for gate, name in ((A.GATE, 'run_g1_deploy.py'), (B.GATE, 'run_g3a_start.py'), (D.GATE, 'run_g3b_read.py')):
    problems, _, _, s, _, _ = C.prepare(gate, C.T5)
    if problems or not s:
        raise SystemExit('%s: %s' % (name, problems))
    p = HERE / name
    src = p.read_bytes().decode('utf-8')
    new, n = re.subn(r"^EXPECTED_STDIN_SHA = '[^']*'", "EXPECTED_STDIN_SHA = '%s'" % s, src, flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
    print(name, s)
