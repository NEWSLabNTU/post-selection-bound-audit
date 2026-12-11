"""Use the established 243 wrapper for a scoped source-relay diagnostic."""

import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'supp07_20261201'))
import capture_readback as capture


if __name__ == '__main__':
    capture.HERE = HERE
    capture.ROUTES['243_source_diag'] = (*capture.ROUTES['243'][:3], 'observe_nuplan_source_243.sh')
    code = capture.remote('243_source_diag', sys.argv[1])
    if code == 0:
        print((HERE / '243_source_diag_stdout.txt').read_text(encoding='utf-8'))
    sys.exit(code)
