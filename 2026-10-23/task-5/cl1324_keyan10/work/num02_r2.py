from terminal24 import *
from difflib import unified_diff
base=P/'dense/numeric_a02'
dest=P/'dense/numeric_a02_r2'
assert h(base/'FILES.json')=='22dee69b4c25e07bb65a4446d92236285f5b4a524caa47734d00c8debe660b86'
pins=json.loads(t(base/'FILES.json'))
delta=''
for n,dig in pins.items():
 x=base/n;y=dest/n
 assert h(x)==dig
 raw=x.read_bytes()
 if n in ('runtime24.py','authority24.py'):
  a=raw.decode()
  if n=='runtime24.py':b=a.replace('type(n) is int and 0<=n<=107','type(n) is int and -1<=n<=107')
  else:
   b=a.replace('        ram=free\n        if n:', '        # -1 is the handoff barrier after scanning and before building banks.\n        need(type(n) is int and -1<=n<=107)\n        ram=free\n        if n:').replace('ram+=banks()+anon','ram+=anon+(banks() if n>0 else 0)')
  assert b!=a
  delta+=''.join(unified_diff(a.splitlines(True),b.splitlines(True),fromfile='a/'+n,tofile='b/'+n))
  raw=b.encode()
 y.parent.mkdir(parents=True,exist_ok=True)
 with y.open('xb') as f:f.write(raw)
 pins[n]=h(y)
with (dest/'FILES.json').open('xb') as f:f.write(json.dumps(pins,sort_keys=True).encode())
q=P/'dense/a02_r2.diff'
with q.open('xb') as f:f.write(delta.encode())
print(h(dest/'FILES.json'),h(q),delta)
