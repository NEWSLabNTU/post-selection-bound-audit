from datetime import datetime as D
f = lambda s: D.strptime(s, '%Y-%m-%d %H:%M:%S')
def sec(x):
    d, r = x.split('-') if '-' in x else ('0', x)
    h, m, s = map(int, r.split(':')); return int(d) * 86400 + h * 3600 + m * 60 + s
start = f('2026-12-24 00:46:39').timestamp() - sec('1-03:34:17')
e = f('2026-12-23 22:01:33').timestamp() - start
print('elapsed at 22:01:33', e)
cpu = [sec(x) for x in ('1-00:45:18', '1-00:39:16', '1-00:37:19')]
now = [.926 * e]
base = .926 * e
print('if the first is 92.6 %%: others from the differences of 00:46: %.2f %.2f' % (100 * (base - (cpu[0] - cpu[1])) / e, 100 * (base - (cpu[0] - cpu[2])) / e))
gained = cpu[0] - base; print('gained by 00:46:39', gained, 's in', sec('1-03:34:17') - e, 's: share %.1f %%' % (100 * gained / (sec('1-03:34:17') - e)))
print('rustc', 210 + 163 + 122 + 120, 'thsxw all six', 107 + 100 + 98.3 + 92.6 + 92.2 + 92.1, 'without the three of S5', 107 + 100 + 98.3)
