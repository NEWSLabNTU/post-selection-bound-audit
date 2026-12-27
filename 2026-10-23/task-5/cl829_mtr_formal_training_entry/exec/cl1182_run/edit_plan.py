from pathlib import Path
p = Path("plan_rows_r5.py"); s = p.read_text(encoding="utf-8"); i = s.index("best = min(")
s = s[:i] + 'print("PLAN_R5 133 %.0f 139 %.0f 241 %.0f rows/s: " % (v133, v139, v241) + "; ".join("%d rows %s (241 until %s)" % (n, hm(end(n)[0]), hm(end(n)[1].get("241", 0))) for n in range(4, 9)) + "; none %s" % hm(end(0)[0]))\n'
p.write_text(s, encoding="utf-8")
