from base28 import *
p=change(t(R/'final28.src'),"            emit('ADMIN_FAULT',unconfirmed=True)","            events=None\n            emit('ADMIN_FAULT',unconfirmed=True)")
u=t(R/'control24.py')
put(R/'final28_r2.src',p)
put(R/'delta_r2.diff',diff(t(q(10)),p,'receipt26.src')+diff(t(q(11)),u,'control24.py'))
print(h(R/'delta_r2.diff'),h(R/'final28_r2.src'))
