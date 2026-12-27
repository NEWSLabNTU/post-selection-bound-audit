"""What the formula would give at the two ends of the delivered estimate (records/ESTIMATE_01.txt). Inputs are expectations, not measurements; the real call reads the real logs.
usage: python -I -B example_count.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import move_count as M

free, zero16 = list(M.SEG), 2 * sum(M.ZERO.values())
assert zero16 == 12294492
for name, hours80, v133, v139, u in (("all cards alone: 06 ends 11:18, the 80 rows 14:31", 3 + 13 / 60, 670, 624, 6147246 / 11040), ("others on the cards: 06 ends 15:51, the 80 rows 17:36", 1.75, 535, 300, 6147246 / 20400),
                                     ("others only on the card of 241: 06 ends 15:51, the 80 rows ended 14:31, both order rows taken", 0, 670, 624, 6147246 / 20400)):
    k = 0 if hours80 == 0 else 2
    w = zero16 + hours80 * 3600 * (v133 + v139) - (2 * 800_000 if k == 0 else 0)      # third state: two segments of 07 are taken by then
    n, shown = M.count(free, w, k, u, v133 + v139, 5400)
    print("EXAMPLE %s ; v %d + %d, u %.0f passes/s -> N = %d" % (name, v133, v139, u, n))
    for x in shown[max(0, n - 1):n + 1]:
        print("   ", x)
