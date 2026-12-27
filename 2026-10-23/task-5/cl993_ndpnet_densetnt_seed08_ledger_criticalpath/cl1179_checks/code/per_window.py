"""CL1179 item 1: the largest difference of each window between two sets of S0 rows of one seed, so that windows can be counted apart. CPU, read only, no labels; first 30 frames, six modes, as compare_formal.py and compare_repeat.py read them.
Usage: python -B per_window.py <folder a> <folder b> <windows.jsonl> <out.jsonl, new>     a folder with S0_0.sqlite is a run of the entry, one with predictions.sqlite is a formal ledger
Prints the totals; they must equal those of the approved comparison programs."""
import json, sqlite3, sys
from pathlib import Path
import numpy as np

windows = sorted({json.loads(x)['window_id'] for x in Path(sys.argv[3]).read_text().splitlines()})


def load(d):
    run = (d / 'S0_0.sqlite').exists(); db = sqlite3.connect(f'file:{(d / ("S0_0.sqlite" if run else "predictions.sqlite")).resolve().as_posix()}?mode=ro', uri=True); m = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    if run: r = {w: (t, bytes(x), bytes(s)) for w, k, t, x, s in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows') if k == 'S0'}
    else:
        r = {}
        for w in windows:
            t, x, s = db.execute("SELECT top_index, xy60, scores FROM predictions WHERE window_id=? AND action='S0'", (w,)).fetchone(); r[w] = (t, np.frombuffer(x, '<f8').reshape(6, 60, 2)[:, :30].tobytes(), bytes(s))
    assert sorted(r) == windows and len(windows) == 5858; return (m['model'], m['seed'], m['checkpoint_sha256'], m['action_table_sha256']), r


(ia, a), (ib, b) = load(Path(sys.argv[1])), load(Path(sys.argv[2])); assert ia == ib, (ia, ib); gap = lambda x, y: float(np.abs(np.frombuffer(x, '<f8') - np.frombuffer(y, '<f8')).max())
rows = [dict(window_id=w, xy_m=gap(a[w][1], b[w][1]), score=gap(a[w][2], b[w][2]), top_differs=a[w][0] != b[w][0], bitwise=a[w] == b[w]) for w in windows]
Path(sys.argv[4]).open('x').write(''.join(json.dumps(r) + '\n' for r in rows)); x = [r['xy_m'] for r in rows]
print('PER_WINDOW', ia[0], ia[1], 'rows', len(rows), 'bitwise_equal', sum(r['bitwise'] for r in rows), 'first_choice_differs', sum(r['top_differs'] for r in rows), 'over_1e-5', sum(v > 1e-5 for v in x), 'over_1e-3', sum(v > 1e-3 for v in x), 'max_m', repr(max(x)), 'max_score', repr(max(r['score'] for r in rows)))
