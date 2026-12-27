from base28 import *
k=R/'cpu28'
d=R/'callback'
prep='00b8d4e717b01202306deac76c857bc88f46184bed77b8cf12e9fe9c83b08183'
a=authenticated(9767)
assert a.count(prep.encode())==2 and h(k/'MANIFEST.json').encode() in a
x=change(change(change(t(q(13)),'WF_CPU_CL1327','WF_CPU_CL1328'),h(N/'cpu/MANIFEST.json'),h(k/'MANIFEST.json')),'5ceaff8860179b92b8044040bb2223fdee55ca8de63b0f6fc7c85d6808b69dcb',prep)
put(d/'receive27.py',x)
y=change(change(t(q(12)),'WF_CPU_CALLBACK27','WF_CPU_CALLBACK28'),h(q(13)),h(d/'receive27.py'))
put(d/'handler27.py',y)
put(R/'wrapper.diff',diff(t(q(13)),x,'receive27.py')+diff(t(q(12)),y,'issuer27.py'))
for i in (d/'receive27.py',d/'handler27.py',R/'wrapper.diff',T/'cl1328_wf_origin/grant28.py'): print(i.name,h(i))
