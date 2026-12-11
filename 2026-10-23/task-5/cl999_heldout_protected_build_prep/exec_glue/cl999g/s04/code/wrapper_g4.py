"""CL999G supplement 04 rehearsal hook: patch one function, then run join_entry.main unchanged.

usage: python -I -B wrapper_g4.py FAULT CONFIG CONFIG_SHA256 PRIVATE_ROOT
FAULT: read_one_short  - the reader returns one window fewer than requested (B3b);
       supp_b_raises   - supplementary item (b) raises (B4);
       partial_write   - the registered writer fails after the third file (C, partial write).
Test-only; the real run calls join_entry.py directly.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import join_entry as JE  # noqa: E402

FAULT = sys.argv[1]
original = JE.load_bound_modules


def patched(cfg):
    ns, identity = original(cfg)
    identity['test_fault'] = FAULT
    if FAULT == 'read_one_short':
        real_read = ns.READER.LabelReader.read

        def read(self, keys):
            return real_read(self, list(keys)[:-1])
        ns.READER.LabelReader.read = read
    elif FAULT == 'supp_b_raises':
        def boom(ctx, data, batch):
            raise ZeroDivisionError('injected fault in supplementary item (b)')
        sys.modules['join_supp'].ITEMS['b'] = boom
    elif FAULT == 'partial_write':
        JE.HOOKS['partial_write_after'] = 3
    else:
        raise SystemExit(4)
    return ns, identity


JE.load_bound_modules = patched
sys.exit(JE.main([sys.argv[0]] + sys.argv[2:]))
