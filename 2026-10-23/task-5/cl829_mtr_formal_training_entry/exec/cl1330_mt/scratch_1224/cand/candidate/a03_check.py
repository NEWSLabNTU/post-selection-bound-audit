"""What release41.check says of releases that fill_ruling43.py let through: check43.py is started as it is, with my files, and only its lines on the period and the first verdict are shown."""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
T5 = Path('D:/Codex/2026-10-23/task-5')
K = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/candidate/check43.py'
S = T5 / 'cl_mainline_signatures_20261224'
F = HERE / 'fill'
for n, ruling in ((1, F / 'OWNER_RULING_01.txt'), (24, S / 'NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md'), (22, F / 'OWNER_RULING_22.txt'), (23, F / 'OWNER_RULING_23.txt'), (21, F / 'OWNER_RULING_21.txt'), (39, F / 'OWNER_RULING_39.txt'),
                  (29, F / 'OWNER_TBD.txt'), (30, F / 'SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'), (31, F / 'OWNER_Case.txt'), (15, F / 'OWNER_RULING_15.txt')):
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(K), str(F / ('OUT_%02d.json' % n)), str(ruling)], capture_output=True, text=True, encoding='utf-8')
    x = [a for a in r.stdout.split('\n') if a.startswith(('filled by', 'hours of', 'evaluated with'))]
    print(n, ruling.name, '| rc', r.returncode, x, r.stderr.strip().split('\n')[-1][:160])
    look = [a for a in r.stdout.split('\n') if a.startswith('LOOK')]
    if n == 1: print('   LOOK lines', look)
