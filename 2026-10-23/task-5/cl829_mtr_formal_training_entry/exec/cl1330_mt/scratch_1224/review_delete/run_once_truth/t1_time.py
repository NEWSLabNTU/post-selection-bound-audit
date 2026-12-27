import importlib, sys, time, json, os
import mk
t = time.time(); w = mk.make('t1_time', entries=10, folders=50, files=18, size=2000, ro=60); print('made', round(time.time() - t, 1), 's')
sys.argv = ['driver.py', str(w)]
import driver; m = driver.m
import cProfile
n = sum(e[1] + e[2] + 1 for e in m.ENTRIES); print('things', n)
for name in ('check', 'state', 'remove'):
    f = getattr(m, name)
    tot = [0.0]
    if name == 'remove': continue
    def g(*a, f=f, name=name):
        t = time.time(); r = f(*a); print(name, round(time.time() - t, 2), 's', round((time.time() - t) / n * 1e6), 'us per thing'); return r
    setattr(m, name, g)
t = time.time(); rc = m.main(['delete', mk.SHA, str(w / 'words.txt')]); el = time.time() - t
print('rc', rc, 'all', round(el, 2), 's', round(el / n * 1e6), 'us per thing')
print('365840 files + 43773 folders at this rate:', round(el / n * 409613), 's')
