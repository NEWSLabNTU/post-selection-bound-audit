"""Corrections of my own test check_one.py -> check_two.py. The checks of the program stay as they are."""
from pathlib import Path

Q = Path(__file__).resolve().parent
t = (Q / 'check_one.py').read_text('utf-8')
for old, new in (
        ("(1, ['F_decision: not readable, ValueError'], was", "(1, ['F_decision: not readable, ' + ('ValueError' if passed else 'JSONDecodeError')], was"),
        ("np.where(can, np.where(n6, 2 * big, big / 2) * np.where(p['W4'] < 0, -1, 1), 0.)),", "np.where(can, np.where(n6, level + .1 + np.abs(p['W4']), level / 2) * np.where(p['W4'] < 0, -1, 1), 0.)),"),
        ("    big = max((abs(y) for y in tau if np.isfinite(y)), default=1.)\n", "    level = np.array([y if 0 < y < np.inf else 1e-6 for y in tau])[fold]\n"
         "    most = max(int((can & (fold == a) & (p['W4'] != 0)).sum()) for a in range(5))\n    print('       windows with a gain of N6 in the fold that has most:', most)\n"),
        ("    blind = {'projection without its sign', 'projection with the other sign'}\n",
         "    # A sign, or numbers made to fit every flag, cannot be told from the records alone; the order of the gain can, from 12 windows of a fold on.\n"
         "    blind = {'projection without its sign', 'projection with the other sign'}\n"
         "    if most < 12:\n        blind |= {'projection is the gain of N6 and a tiny number where that is zero', 'projection is the threshold and the gain of N6 on top'}\n"),
        ("        f = out / 'x'\n        variant(k + ' both', c, k not in set(sys.argv[4].split(';')) if len(sys.argv) > 4 else k not in blind, both=True)\n",
         "        variant(k + ' both', c, k not in blind, both=True)\n")):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
(Q / 'check_two.py').write_text(t, 'utf-8', newline='\n')
