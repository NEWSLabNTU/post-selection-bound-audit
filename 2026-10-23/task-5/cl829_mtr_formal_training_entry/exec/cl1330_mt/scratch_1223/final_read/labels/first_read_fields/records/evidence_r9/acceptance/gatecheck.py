import inspect, shutil, sys
from attack2 import K, W, out
for nm, drop in (('both', ('F_product', 'F_statistics')), ('one', ('F_product',))):
    f = out / nm
    shutil.copytree(W / 's06', f, ignore=shutil.ignore_patterns('later*', *drop))
    v = K.verdict(f)
    print(drop, 'absent: exit', v[0], '|', v[5], '| F', v[1], '| C', v[2], v[3])
v = K.verdict(W / 's06_write_none')
print('s06_write_none before finish(): exit', v[0], '|', v[5], '| F', v[1], '| C', v[2], v[3])
