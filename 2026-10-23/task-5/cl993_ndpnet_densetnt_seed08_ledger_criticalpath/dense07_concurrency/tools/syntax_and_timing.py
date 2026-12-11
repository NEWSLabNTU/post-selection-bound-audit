"""Two small saved checks (no inline code): (1) every Python tool and the Python bodies of the remote scripts parse;
(2) how long the executor's 00:17 full-table count held the 06 database (time -> query_finished_at, which brackets
connect + query + close).
Usage: python -B syntax_and_timing.py <dense07_concurrency folder> <progress_20261207.txt>
"""
import ast
import datetime
import json
import re
import sys
from pathlib import Path

root, progress = Path(sys.argv[1]), Path(sys.argv[2])
bad = 0
for p in sorted(root.glob('tools/*.py')) + sorted(root.glob('rehearsal/standin/*.py')):
    try:
        ast.parse(p.read_text(encoding='utf-8'), str(p))
        print('PARSES', p.relative_to(root))
    except SyntaxError as e:
        bad += 1
        print('SYNTAX ERROR', p.relative_to(root), e)
for p in sorted(root.glob('scripts/*.sh')):
    text = p.read_text(encoding='utf-8')
    bodies = re.findall(r"<<'PY'\n(.*?)\nPY\n", text, re.S)
    for i, body in enumerate(bodies):
        try:
            ast.parse(body, f'{p.name}#{i}')
            print('PARSES', p.relative_to(root), 'python body', i)
        except SyntaxError as e:
            bad += 1
            print('SYNTAX ERROR', p.relative_to(root), 'python body', i, e)
j = json.loads(progress.read_text(encoding='utf-8').splitlines()[-1])
d = (datetime.datetime.fromisoformat(j['query_finished_at']) - datetime.datetime.fromisoformat(j['time'])).total_seconds()
print(f'00:17 reading: time {j["time"]} query_finished_at {j["query_finished_at"]} -> {d:.3f} s at {j["committed_rows"]:,} rows')
print('RESULT', 'PASS' if bad == 0 else f'FAIL {bad}')
raise SystemExit(1 if bad else 0)
