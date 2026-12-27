from common3 import *
for f in ('s06', 's07', 's08', 's06_refused', 's07_refused', 's08_refused', 's06_C_breaks', 's06_write_once'):
    print(f, K.verdict(SEALED / f))
for r, fs in (('jointA', ('s06', 's07', 's08')), ('jointB', ('s06', 's07_refused', 's08'))):
    c, b, h, st = judge(SEALED / r / 'aggregate', [SEALED / x for x in fs])
    print(r, c, b, len(h), st[0])
