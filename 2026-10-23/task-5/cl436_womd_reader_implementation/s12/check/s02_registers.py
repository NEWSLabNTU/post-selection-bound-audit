"""CL436 supplement 12: the two truth-access registers, read only (how T1's rehearsals were registered: not there).

Prints digest, number of lines and every line number that names CL436. Judges nothing and writes nothing.
"""
import hashlib
import pathlib
import re

T5 = pathlib.Path(__file__).resolve().parents[3]
for rel in ('cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md',
            'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md'):
    b = (T5 / rel).read_bytes()
    lines = b.decode('utf-8', 'replace').split('\n')
    hit = [i + 1 for i, x in enumerate(lines) if re.search(r'cl436', x, re.I)]
    print(hashlib.sha256(b).hexdigest(), rel, '| lines', len(lines), '| lines naming CL436', len(hit), hit[:20])
