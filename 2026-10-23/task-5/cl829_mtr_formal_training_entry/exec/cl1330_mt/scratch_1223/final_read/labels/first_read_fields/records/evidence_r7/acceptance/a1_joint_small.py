from common3 import *
for name, first in (('menus', 'g_menus'), ('top1', 'g_top1')):
    fs = [HERE / first, SEALED / 's07', SEALED / 's08']
    rc, note, root, r, p = joint(fs, 'j_' + name)
    c, b, h, st = judge(root, fs)
    print(name, 'writer', rc, '| check_extra36', c, b[:6], 'held', len(h), '| statistics', st[0], st[1][:3], '| status', J(root / N['projection'])['status'], 'site suppressed', len(J(root / N['projection'])['site']['suppressed']))
fs = [HERE / 'g_top1', SEALED / 's07_refused', SEALED / 's08_refused']
rc, note, root, r, p = joint(fs, 'j_top1_one')
c, b, h, st = judge(root, fs)
print('top1, one passer', rc, c, b[:6], len(h), st[0])
