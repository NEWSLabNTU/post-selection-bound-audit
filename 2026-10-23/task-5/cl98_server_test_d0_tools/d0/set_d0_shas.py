"""CL v0.98 D0 local helper: write the step 1 stdin SHA and the step 2 remote file SHA into their runners, once the remote files are final.  Neither depends on the runner files."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import d0_common as D  # noqa: E402
import run_d0_preflight as P  # noqa: E402

C = D.C
problems, _, _, stdin_sha, _ = C.prepare(P.GATE, C.T5)
if problems or not stdin_sha:
    raise SystemExit(problems)
script_sha = C.sha(D.Joined('remote_d0_execute.py').read_bytes())
for name, pattern, value in (('run_d0_preflight.py', r"^EXPECTED_STDIN_SHA = '[^']*'", "EXPECTED_STDIN_SHA = '%s'" % stdin_sha), ('run_d0_execute.py', r"^EXPECTED_SCRIPT_SHA = '[^']*'", "EXPECTED_SCRIPT_SHA = '%s'" % script_sha)):
    p = HERE / name
    new, n = re.subn(pattern, value, p.read_bytes().decode('utf-8'), flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
    print(name, value)
