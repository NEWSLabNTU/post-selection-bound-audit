"""One table of a round of tests: every exit code and last line, from the logs of the streams, against what was asked for. Usage: round_table.py <round> <folder of outputs> <file with the names of the round before>"""
import re
import sys
from pathlib import Path
V = Path(__file__).resolve().parents[1]
logs = sorted((V.parent / 'scratch_1224/logs').glob(sys.argv[1] + '-*.log'))
rows = [m for p in logs for m in re.findall(r'^(\S+)\.txt exit (\d+) \| (.*?) \| (\d\d:\d\d:\d\d)$', p.read_text('utf-8'), re.M)]
MUST_FAIL = {'with_without44_itself'}
bad = [r[0] for r in rows if (r[1] == '0') == (r[0] in MUST_FAIL)]
for r in sorted(rows, key=lambda r: r[3]):
    print(*r, sep=' | ')
there = {p.stem for p in Path(sys.argv[2]).glob('*.txt')}
print('streams', len(logs), 'outputs', len(rows), 'twice', sorted({r[0] for r in rows if [x[0] for x in rows].count(r[0]) > 1}), '| files without a line in a log', sorted(there - {r[0] for r in rows}))
print('of the round before, not run', sorted(set(Path(sys.argv[3]).read_text('utf-8').split()) - {r[0] for r in rows}))
print('NOT AS ASKED', bad)
