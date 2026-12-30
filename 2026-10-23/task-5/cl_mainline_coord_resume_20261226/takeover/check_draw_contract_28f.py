from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "216": [
    "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
    "409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"
  ],
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "735": [
    "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
    "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
  ],
  "736": [
    "cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt",
    "7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"
  ],
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "772": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
    "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1"
  ],
  "773": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_T2_28F.txt",
    "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


# Deterministic integer positions only. No arrays read, no draws saved, no models or handlers imported.
import numpy as np
pair(735)
pair(772)
print('numpy',np.__version__)
target=re.findall(r'^C380 \| line \| .*?MATRIX rows=20000 sha256=([a-f0-9]{64})"',v[735],re.M)
check('historical pin in signed report',len(target),1)
n=5858
check('old universe count', "need(n == 5858, 'window count')" in v[730],True)
check('old matrix compared to all NDPNet seeds', "all(c.boot == dig for c in raw['NDPNet'])" in v[730],True)
check('candidate order and stream',all(x in v[759] for x in ('range(0,len(M),100)','gen.integers(0,n,(100,n))','np.random.PCG64(20261115)',"dtype='<i8'")),True)
check('reference stream',all(x in v[216] for x in ('g.integers(0,n,(2000,n))','g.integers(0,n,(18000,n))','np.random.PCG64(20261115)',"dtype='<i8'")),True)
g=np.random.Generator(np.random.PCG64(20261115))
h=sha256()
count=0
for _ in range(200):
    b=g.integers(0,n,(100,n))
    h.update(memoryview(np.ascontiguousarray(b,dtype='<i8')).cast('B'))
    count+=len(b)
check("row count",count,20000)
check("T2 streamed bytes equal C380",h.hexdigest()==target[0],True)
check("post",sha(script.read_bytes()),sys.argv[1])
