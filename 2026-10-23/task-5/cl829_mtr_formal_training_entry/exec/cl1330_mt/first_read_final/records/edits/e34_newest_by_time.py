"""Edit 34, watch/test_watch41.py only: 'the newest run' of a case is the one that started last by its own record, not the one with the highest number: plain_13 is a run of the program before this
version, kept for a comparison, and on the new test folder it has the highest number. Also the line number of a claim. First output kept: records/final31/test_watch41_before_e34.txt.
Usage: e34_newest_by_time.py <folder>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
def ch(n, a, b):
    p = R / n; t = p.read_text('utf-8')
    assert t.count(a) == 1, (n, t.count(a), a[:50])
    p.write_text(t.replace(a, b), 'utf-8', newline='\n')
ch('watch/test_watch41.py', "key=lambda p: int(p.name.rsplit('_', 1)[1])) / 'root'      # the newest that is over", "key=lambda p: json.loads((p / 'root/admin/START_20261006_01.json').read_bytes())['at']) / 'root'      # the newest that is over, by its record")
ch('watch/test_watch41.py', "    new = OUT / name\n    for k in", "    print('taken', src.parent.name)\n    new = OUT / name\n    for k in")
ch('WATCH_MTR_WOMD_FIRST_READ_20261224.md', 'RULING_20261224_0108.txt | 20 |', 'RULING_20261224_0108.txt | 16 |')
