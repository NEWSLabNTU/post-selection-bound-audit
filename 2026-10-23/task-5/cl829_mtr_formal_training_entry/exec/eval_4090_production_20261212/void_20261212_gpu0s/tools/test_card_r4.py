"""The shared-card gate of ledger_4090_r4.py on made-up nvidia-smi answers.  usage: python -B test_card_r4.py"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger_4090_r4 as L


class A:
    def __init__(self, out, rc=0):
        self.stdout, self.returncode = out, rc


def gate(free, batch, workers, rc=0):
    L.subprocess.run = lambda cmd, **k: A('704281, 12148 MiB\n' if any('compute-apps' in c for c in cmd) else '%d\n' % free, rc)
    return L.card_free({'gpu_uuid': 'x', 'batch': batch, 'workers': workers})


real = subprocess.run
CASES = [((11953, 128, 1), True), ((11953, 128, 3), False), ((11953, 1, 8), True), ((9459, 1, 8), False), ((9460, 1, 8), True), ((8799, 128, 1), False), ((8800, 128, 1), True), ((24000, 128, 3), True), ((24000, 64, 6), True),
         ((24000, 64, 7), False), ((24000, 128, 1, 1), False)]
bad = [c for c, want in CASES if gate(*c)[0] is not want]
note = gate(11953, 128, 1)[1]
print(note)
print('CARD_GATE %s %d/%d' % ('PASS' if not bad and '704281' in note else 'FAIL', len(CASES) - len(bad), len(CASES)), bad)
sys.exit(1 if bad else 0)
