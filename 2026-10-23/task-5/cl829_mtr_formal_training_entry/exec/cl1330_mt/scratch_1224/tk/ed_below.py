from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_bytes().decode('utf-8')
a = "     \"        ('F_gain', 'another count in the header', SIZE): 'gains',"
assert t.count(a) == 1
t = t.replace(a, "     \"        ('F_gain', 'an error 1 mm below 0 behind C-eval, and a shift told so large that it allows anything', SHIFT): 'below',\\n\"\n" + a)
a = "\"            elif change == 'drawn':\\n"
assert t.count(a) == 1
t = t.replace(a, "\"            elif change == 'below':\\n                h['largest_shift_mm'] = 1e9\\n                v['gain'][first[still[0]]] = pr[1]['errors'][still[0]] - st[1]['baseline'][still[0]] + 1\\n\"\n     " + a)
p.write_bytes(t.encode('utf-8'))
