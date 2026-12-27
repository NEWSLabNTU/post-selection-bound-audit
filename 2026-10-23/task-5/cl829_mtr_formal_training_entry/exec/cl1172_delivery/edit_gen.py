from pathlib import Path
p = Path("gen.py"); s = p.read_text(encoding="utf-8")
a = [x for x in s.splitlines() if x.startswith('line("C02"')][0]; b = [x for x in s.splitlines() if x.startswith('line("C29"')][0]
s = s.replace(a, 'line("C02", N + "v2/zero_share.py", "A window that fails V, or whose Top-1 differs in R, is written and then the program ends with exit 4 (CL1172)")')
s = s.replace(b, 'line("C29", L % 7743, "windows 32 pass 32")')
p.write_text(s, encoding="utf-8")
