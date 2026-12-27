"""Third summary: the windows whose first formal batch has fewer than 96 rows, if they were filled to 128 as well. usage: python -I -B sum_low.py PAD.txt"""
import json, sys
from pathlib import Path
d = [json.loads(x[5:]) for x in Path(sys.argv[1]).read_text().splitlines() if x.startswith("ZERO ")]
q = [x for x in d if x["n1_rows"] and x["first_formal_batch"] < 96]
print("LOW %d windows with N1 rows and a first formal batch below 96 rows: filled to 128 the six modes would differ from S0 in %d, by up to %.6f m" % (len(q), sum(x["at_128"]["six_m"] > 0 for x in q), max(x["at_128"]["six_m"] for x in q)))
