"""Public files only. Account reads and possible peak without accessing study inputs."""
from pathlib import Path
import hashlib,json,math
q=Path(__file__).resolve().parent
root=q.parents[2]
def h(b):return hashlib.sha256(b).hexdigest()
for i,(host,script) in enumerate([(241,'src241'),(243,'src243'),(243,'trace243'),(243,'sdc243'),(243,'meta243')],8971):
 p=root/'cl131_post_seed2_tools/phase_b/ssh_log'/('%04d_10.4.42.%d'%(i,host))
 m=json.loads((p/'meta.json').read_bytes())
 print(m)
 if m['rc'] or m['request_sha256']!=h((q/(script+'.sh')).read_bytes()):raise ValueError(i)
 for k in ('request','stdout','stderr'):
  b=(p/(k+'.txt')).read_bytes()
  print(k,len(b.splitlines()),h(b))
  if k=='request':b=b.replace(b'\r\n',b'\n')
  if h(b)!=m[k+'_sha256']:raise ValueError(k)
a=1314180231168
budget=127031857991
# Excerpt has no headers. Scenario charges both byte columns together. No removal.
public_columns=247347132789+414119731200
h5_proxy=math.ceil(65000000000*4817/2915)
print('base ledger and history',budget,'excerpt both',public_columns,'scaled S14 cap proxy',h5_proxy)
for concurrent in (0,200000000000,400000000000):
 base=budget+public_columns+h5_proxy+concurrent
 for rest in (100000000000,300000000000):
  print('concurrency',concurrent,'scene maps other',rest,'peak',base+rest,'remaining',a-base-rest)
print('max additional all-in',a-budget-public_columns-h5_proxy)
print('home free change',116839526400-142435663872)
