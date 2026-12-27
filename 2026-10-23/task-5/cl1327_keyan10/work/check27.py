from base27 import *
q={i:authenticated(i) for i in range(9754,9765)}
ev=json.loads(t(O/'event26.json'))
assert h(O/'event26.json').encode() in q[9761] and h(O/'event26.json').encode() in q[9762]
assert sha(wire(ev['decision'])).encode() in q[9762]
assert b'PASSIVE_PREDECESSOR' in q[9762] and b'"registered":false' in q[9762]
assert ev['decision']['until_ns']==1797660000000000000
print('WF-O',datetime.datetime.fromtimestamp(1797660000-14520))
cpu=N/'cpu'
m=json.loads(t(cpu/'MANIFEST.json'))
assert len(m)==13 and all(h(cpu/f)==v for f,v in m.items())
z=zipfile.ZipFile(cpu/'wf24/WF21_tree.zip')
assert len(z.namelist())==81
prep=next(l for l in q[9763].splitlines() if l.startswith(b'{"archive":'))
assert sha(prep+b'\n').encode() in q[9763] and json.loads(prep)['issued'] is False
assert sha(prep+b'\n') in t(N/'cpu_parent/receive27.py')
print('COLD',sha(prep+b'\n'))
a=json.loads(q[9764]);i=a['cache']['init_seconds']
g=(172800-7200-i)/133.5
elapsed=(a['at_ns']-a['cache']['at_ns'])*1e-9
assert a['status']=='unconfirmed' and not a['released']
print('Dense',g,elapsed,elapsed/g,(1-g/elapsed)*100,a['original_memory_kib']['VmHWM']/1048576)
f=mt/'cl1324_mt/fitted'
M=mt/'cl1327_mt'
mm=t(M/'OVERLAY.tsv').splitlines()
assert len(mm)==30
for l in mm:
 v,n=l.split('\t')
 assert v==h(M/n if (M/n).exists() else f/n)
for file in ('main.py','three.py'):
 ast.parse(t(M/file))
 print(diff(t(f/file),t(M/file),file))
dd=d.parent/'cl1327_dense'
print('MTR 30 checked, native.loss.J/last and acted+empty+abstain; certificate frozen')
print('HP room',107045211160-54079762432,107045211160-54079762432-43569696240)
print('receipt',sha(q[9762]),sha(q[9764]))
