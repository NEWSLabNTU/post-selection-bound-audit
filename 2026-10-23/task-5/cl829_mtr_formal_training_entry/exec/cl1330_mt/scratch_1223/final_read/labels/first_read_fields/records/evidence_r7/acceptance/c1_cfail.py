"""C failed in the stream (sealed seed s06_C_breaks): can a person tell from the program whether the F records are good?"""
from common3 import *
print('as sealed        ', K.verdict(SEALED / 's06_C_breaks'))
f = copy_seed(SEALED / 's06_C_breaks', 'c1_a')
edit(f, 'F_statistics', head(lambda h: h.update(table=None)))
edit(f, 'F_product', arrays(lambda v: v['errors'].__iadd__(1000.)))
edit(f, 'F_endpoint', doc(lambda x: x.update(cells={}, unit='km')))
edit(f, 'F_profile', doc(lambda x: x.update(cells={})))
print('F records damaged', K.verdict(f))
g = HERE / 'g_nocert'
print('no C offered     ', K.verdict(g))
fs = [g, SEALED / 's07', SEALED / 's08']
rc, note, root, r, p = joint(fs, 'c1_j')
c, b, h, st = judge(root, fs)
print('joint, one seed without C: writer', rc, '| extra', c, b, '| statistics', st[0])
fs = [SEALED / 's06_C_breaks', SEALED / 's07', SEALED / 's08']
print('jointly with s06_C_breaks:', judge(joint(fs, 'c1_k')[2], fs)[:2])
