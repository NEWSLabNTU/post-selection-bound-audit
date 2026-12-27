"""When does the registered pooled correlation come out undefined without a marker? One seed of s06 with every deletion gain zero."""
import re
src = open('fz_proj.py', encoding='utf-8').read()
src = src.replace("pz = r.choice([0, .3, .9, 1.])", "pz = r.choice([0, .3, .9])").replace("n = int(r.choice([5, 6, 8, 12, 25, 60, 200]))", "n = int(r.choice([60, 200]))")
exec(compile(src, 'fz_proj_large', 'exec'))
