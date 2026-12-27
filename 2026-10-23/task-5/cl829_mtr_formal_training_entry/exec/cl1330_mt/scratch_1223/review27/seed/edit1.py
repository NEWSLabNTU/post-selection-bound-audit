from pathlib import Path
import json
M = Path(__file__).resolve().parent
t = (M / 'try.py').read_text()
a = "    path, sha = issue41.issue("
assert t.count(a) == 1
t = t.replace(a, "    if name.startswith('spare'):\n        (here / 'spare').mkdir()\n        more['spare_root'] = str(here / 'spare')\n" + a)
a = "    for s in sorted((root / 'records_20261006').iterdir()):\n"
assert t.count(a) == 1
t = t.replace(a, "    for s in sorted(q for b in (root, *root.parent.glob('spare/*')) for q in (b / 'records_20261006').iterdir()):\n")
(M / 'try.py').write_text(t)
c = json.loads((M / 'cases.json').read_text())
c.update(spare_again=[["root_records", "C_breaks:1"], [], ["stage"], None, False],
         spare_again_dies=[["root_records", "C_breaks:1", "die"], [], ["stage"], None, True],
         three=[["stage", "moved_truth", "C_breaks:1"], [], ["stage", "accept", "stage"], None, False],
         three_dies=[["stage", "moved_truth", "C_breaks:1", "die"], [], ["stage", "accept", "stage"], None, True],
         C_accept=[["C_breaks:9", "refuse:1"], [], ["stage", "accept", "check"], None, False],
         C_silent=[["C_breaks:9", "silent:1", "lasting"], [], ["accept", "accept", "check", "accept"], None, False])
(M / 'cases.json').write_text(json.dumps(c))
