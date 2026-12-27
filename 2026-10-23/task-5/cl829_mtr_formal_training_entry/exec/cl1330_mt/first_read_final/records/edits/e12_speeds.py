"""Edit 12: the made-up scenes of the dress run have two speeds groups only, both well filled: with 60 windows three groups leave one empty in a training set."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
for name, pairs in {
 'rehearsal/labels_try42.py': [("def scene(i, objects, moves, dtype):\n", "def scene(i, objects, moves, dtype, speed=(3, 15)):\n"),
   ("rng.uniform(3, 15) if moves or k != ego else 0.", "rng.uniform(*(speed if k == ego else (3, 15))) if moves or k != ego else 0.")],
 'rehearsal/dress42.py': [("        s = L.scene(i, m + k, i % 7 != 3, (np.float32, np.float64)[i % 5 == 2])\n",
   "        s = L.scene(i, m + k, i % 7 != 3, (np.float32, np.float64)[i % 5 == 2], ((.5, SPEED[0] - .5), (SPEED[1] + .5, SPEED[1] + 12))[i % 2])      # two speed groups, or some training set lacks one\n"),
   ("AGENT = (", "from fit29.cl240_core import SPEED_CUTS as SPEED\nAGENT = (")]}.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
print('done')
