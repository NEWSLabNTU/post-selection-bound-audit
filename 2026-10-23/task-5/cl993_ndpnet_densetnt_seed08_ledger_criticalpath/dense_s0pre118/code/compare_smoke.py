"""CL1076 step 3: S0 rows of the r4 smoke run against the S0 rows of the 12-11 main arm on 118 (entry r1), same windows.
Usage: python -B compare_smoke.py <smoke S0_0.sqlite> <12-11 folder> <windows file>. A record, not a gate (exit 0)."""
import sqlite3, sys
import numpy as np


def ro(p):
    return sqlite3.connect(f'file:{p}?mode=ro', uri=True)


new = {r[0]: r[1:] for r in ro(sys.argv[1]).execute("SELECT window_id, top_index, xy30, scores FROM rows WHERE key='S0'")}
wins = open(sys.argv[3]).read().split()
print('SMOKE windows', len(wins), 'rows', len(new), 'same_windows', set(new) == set(wins))
for folder in ('smoke', 'run'):
    db = ro(f'{sys.argv[2]}/{folder}/main_0.sqlite')
    old = {w: db.execute("SELECT top_index, xy30, scores FROM rows WHERE window_id=? AND key='S0'", (w,)).fetchone() for w in wins}
    worst = max(float(np.abs(np.frombuffer(old[w][1], '<f8') - np.frombuffer(new[w][1], '<f8')).max()) for w in wins)
    print('SMOKE_VS', folder, 'bitwise_equal', sum(old[w] == new[w] for w in wins), 'of', len(wins), 'max_abs_m', worst)
    w = wins[0]; x = bytearray(new[w][1]); x[0] ^= 1
    print('SMOKE_NEGATIVE', 'fails as required' if (new[w][0], bytes(x), new[w][2]) != old[w] else 'DID NOT FAIL')
