"""check_records40.py ends without a verdict in another way than by an exception of subprocess.run: which actions the hold offers."""
import subprocess, sys
from pathlib import Path
from types import SimpleNamespace as NS
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
sys.path.insert(0, str(W / 'next5/code'))
import common41 as c, seed41
ONE = Path(__file__).resolve().parent
k = 1
while (ONE / ('no_verdict_%02d' % k)).exists():
    k += 1
root = ONE / ('no_verdict_%02d' % k)
for x in ('admin', 'orders', 'joint'):
    (root / x).mkdir(parents=True)
rel = NS(sha='ab' * 32, mode='made-up', doc=dict(root=str(root), spare_root='none', run='x', poll_seconds=.1))


class Stop(BaseException):
    pass


for label, rc, err in (('killed by the memory killer of Linux', -9, b''), ('died at its import', 1, b'Traceback (most recent call last):\nMemoryError\n')):
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.holds, s.folders = c.Run(rel), 20261006, 0, 0, [root]
    s.truth = NS(opened=True, scanned=[1], unannotated=0)
    s.src = NS(files=NS(files=0, bytes=0))
    out = NS(receipts={}, unrecorded={})
    s.stage = lambda: out
    seed41.staged = NS(unfinished=lambda o: [], handed=lambda o: {})
    seed41.subprocess = NS(run=lambda *a, **k: subprocess.CompletedProcess(a, rc, b'', err))

    def wait(state, allowed, **more):
        print(label, '| rc', rc, '| stdout empty | hold', state, allowed)
        raise Stop
    s.wait = wait
    try:
        s.run()
    except Stop:
        pass
