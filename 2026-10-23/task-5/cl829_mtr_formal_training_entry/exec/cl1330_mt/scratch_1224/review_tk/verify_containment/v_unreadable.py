"""Finding 3: one file that is there and cannot be read when the acceptance runs. argv: folder of the program, new folder. The program's own acceptance() of seed41 is asked with verdict() in this process."""
import json
import os
import shutil
import sys
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
sys.path.insert(0, str(BASE / sys.argv[1] / 'code'))
import check_records42 as K

SRC = BASE / 'scratch_1224/w/run41/v2/plain_06/root/records_20261006/stage_01'
OUT = HERE / sys.argv[2]
OUT.mkdir()
names = [p.name for p in SRC.iterdir()] if sys.argv[1] == 'first_read_two_kept' else [p.name for p in SRC.iterdir() if p.name not in ('F_gain', 'F_pick')]
f = OUT / 'stage_01'
f.mkdir()
for n in names:
    shutil.copyfile(SRC / n, f / n)
read = Path.read_bytes
say = lambda w, v: print('%-34s exit %d, F %s, C %s | %s' % (w, v[0], 'REFUSED %s' % v[1] if v[1] else 'ACCEPTED', v[2], [x[:80] for x in v[4] if 'F_gain' in x or 'F_pick' in x or 'F_decision' in x]))
say('all readable', K.verdict(f))
for arm in ('F_decision', 'F_gain', 'F_pick'):
    if arm not in names:
        continue
    for e in (OSError(5, 'made-up'), MemoryError()):
        def sick(self, arm=arm, e=e):
            if self == f / arm:
                raise e
            return read(self)
        Path.read_bytes = sick
        say('%s, %s' % (arm, type(e).__name__), K.verdict(f))
        Path.read_bytes = read
say('asked once more, readable again', K.verdict(f))
