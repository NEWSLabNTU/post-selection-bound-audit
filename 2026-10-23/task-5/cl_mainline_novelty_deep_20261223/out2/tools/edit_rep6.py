import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report.py"; s = open(p, encoding="utf-8").read()
a = 'w("**前提文件。**'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, 'w("SUPERSEDED-OK run_checks.py 第一次运行用的就是这一份，新的一份只重跑了第 4 条，两份都要绑定 [C15][C16]"); w("")\n' + a)
open(p, "w", encoding="utf-8", newline="\n").write(s)
