# -*- coding: utf-8 -*-
"""CL107 local helper (as cl99_formal/set_stdin_sha.py): write the current stdin SHA of the prerun start and status gates into
their runners.  The start gate gets none while T8_ROOTS_V3.json has roots without evidence: then its line stays PENDING and the
reason is printed.  The stdin holds no runner bytes, so this cannot change the SHA it writes.  usage: python -B set_prerun_sha.py"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent / 'cl98_server_test_d0_tools'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_prerun_start as A  # noqa: E402
import run_prerun_status as B  # noqa: E402

# r7: the start runner starts s02 only; the status runner keeps s01 (used, unchanged) and gets s02 (S02_STATUS_STDIN_SHA)
for gate, name, line in ((A.GATE, 'run_prerun_start.py', 'EXPECTED_STDIN_SHA'), (B.GATE_S02, 'run_prerun_status.py', 'S02_STATUS_STDIN_SHA')):
    problems, _, _, s, _ = C.prepare(gate, C.T5)
    if problems or not s:
        new_value = 'PENDING'
        print(name, 'PENDING:', problems)
    else:
        new_value = s
        print(name, s)
    p = HERE / name
    src = p.read_bytes().decode('utf-8')
    new, n = re.subn(r"^%s = '[^']*'" % line, "%s = '%s'" % (line, new_value), src, flags=re.M)
    assert n == 1
    p.write_bytes(new.encode('utf-8'))
