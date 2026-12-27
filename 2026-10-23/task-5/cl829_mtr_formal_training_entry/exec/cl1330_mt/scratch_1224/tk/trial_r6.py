"""The delivery on trial names: the files that are made at the end are taken from the trial folder. Usage (from cl1330_mt): trial_r6.py <filled.md> <trial folder below cl1330_mt> <out.md>"""
import sys
from pathlib import Path
t, T = Path(sys.argv[1]).read_text('utf-8'), sys.argv[2].rstrip('/')
W = 'first_read_two_kept/'
for a, b in ((W + 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '/WATCH.md'), (W + 'RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json', '/RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json'), (W + 'PROGRAMS_MTR_WOMD_20261225_r3.json', '/PROGRAMS_MTR_WOMD_20261225_r3.json'),
             *((W + 'records/' + n, '/records/' + n) for n in ('PROGRAMS_OLD_NEW_20261225_r3.txt', 'LINES_OLD_NEW_20261225.txt', 'CANDIDATE_20261225_r3.txt', 'LOCK46_TRY_20261225.txt'))):
    assert a in t, a
    t = t.replace(a, T + b)
Path(sys.argv[3]).write_text(t, 'utf-8', newline='\n')
