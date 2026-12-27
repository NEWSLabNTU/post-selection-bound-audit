"""Made-up receipts of the 60-window run, laid out as unpack_dress.py would, to try dress_numbers.py. Usage: try_numbers.py <new folder>"""
import shutil
import sys
from hashlib import sha256
from pathlib import Path
A = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/gen60/parents_02/root/admin')
O = Path(sys.argv[1])
O.mkdir()
for s in (20261006, 20261007, 20261008):
    for n in ('PRELABEL_%d.json' % s, 'START_prelabel_%d_01.json' % s, 'EXIT_prelabel_%d_01.json' % s):
        shutil.copy(A / n, O / n)
shutil.copy(A / 'RELEASE.json', O / 'RELEASE.json')
(O / 'chain.txt').write_text('2026-12-24 01:29:41 eight accepted\n2026-12-24 01:29:41 check rc 0\n2026-12-24 01:31:41 prelabel rc 0\n')
(O / 'govern.log').write_text('x -> 3.0 MB/s\ny -> 7.5 MB/s\n')
print(sha256((O / 'RELEASE.json').read_bytes()).hexdigest())
