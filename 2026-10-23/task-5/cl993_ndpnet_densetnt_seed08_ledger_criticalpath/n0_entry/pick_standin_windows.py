"""Pick the CPU stand-in windows for the N0 checks from the window table (no labels).

Rule, fixed before any check runs: the window with L = 0 that sorts first by window_id (N1/N1b have no draws there),
the window with the smallest positive L, the median-L window, and the window with the largest L
(ties by window_id). Prints n, L and the number of inputs the checks build for each.
Usage: python -B pick_standin_windows.py WINDOWS_JSONL OUT_LIST
"""
import json, sys
from pathlib import Path

rows = [json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines()]
key = lambda r: (len(r['outside']), r['window_id'])
rows.sort(key=key)
zero = [r for r in rows if not r['outside']]
pos = [r for r in rows if r['outside']]
picked = ([zero[0]] if zero else []) + [pos[0], pos[len(pos) // 2], pos[-1]]
total = 0
for r in picked:
    n, L = len(r['roster']) - 1, len(r['outside'])
    actions = 1 + n + n * L + n
    builds = 2 * n * L + actions * 2 + 8 * n * L + 2 * actions * 2  # P N1/N1b, P N2 (+refs), T N1/N1b, T N2 (+refs)
    total += builds
    print(r['window_id'], 'n', n, 'L', L, 'actions', actions, 'inputs built', builds)
print('windows', len(picked), 'total inputs built', total, 'L=0 windows', len(zero), 'of', len(rows))
Path(sys.argv[2]).write_text(''.join(r['window_id'] + '\n' for r in picked))
