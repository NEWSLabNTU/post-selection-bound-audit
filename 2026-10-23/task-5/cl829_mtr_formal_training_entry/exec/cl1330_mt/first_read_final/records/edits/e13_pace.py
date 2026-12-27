"""Edit 13: edit 12 put right: another name for the argument, and three speed groups of one third each (below .5, .5 to 5, above 5 m/s)."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
for name, pairs in {
 'rehearsal/labels_try42.py': [("moves, dtype, speed=(3, 15)):", "moves, dtype, pace=(3, 15)):"), ("rng.uniform(*(speed if k == ego else (3, 15)))", "rng.uniform(*(pace if k == ego else (3, 15)))")],
 'rehearsal/dress42.py': [("i % 7 != 3, (np.float32, np.float64)[i % 5 == 2], ((.5, SPEED[0] - .5), (SPEED[1] + .5, SPEED[1] + 12))[i % 2])      # two speed groups, or some training set lacks one\n",
   "i % 3 > 0, (np.float32, np.float64)[i % 5 == 2], (None, (1, 4), (6, 17))[i % 3])      # a third in each speed group, or some training set lacks one\n"),
   ("from fit29.cl240_core import SPEED_CUTS as SPEED\n", "")]}.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
print('done')
