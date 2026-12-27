import os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/mk_second.py"; s = open(p, encoding="utf-8").read()
a = "- an ordinary baseline (constant velocity, linear regression) in a results table of a paper that does not study input selection or input change: not an output-side arm."
b = "Reading of the C rule used in this pass (not part of the first-round yardstick; say so in 'against' if a verdict hangs on it): an ordinary baseline such as constant velocity in a results table is not an output-side arm unless the paper studies input selection or input change and sets the baseline against it."
assert s.count(a) == 1; open(p, "w", encoding="utf-8", newline="\n").write(s.replace(a, b)); print("ok")
