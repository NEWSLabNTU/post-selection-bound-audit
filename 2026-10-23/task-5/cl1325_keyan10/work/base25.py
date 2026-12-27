from pathlib import Path
import sys,ast,hashlib,json,math
sys.path.insert(0,'cl1324_keyan10/work')
from checkdoc24 import *
Y=T/'cl1325_keyan10'
X=Y/'work'
D=P/'dense'
U=D/'numeric_a02_r2'
G=T/'cl_mainline_next_after1324_20261218/NEXT_KEYAN10_AFTER_CL1324.md'
V=G.with_name('CLAIMS_'+G.stem+'_2.txt')
g=lambda n:claims(G)['C%02d'%n][0]
assert h(G)=='05110cfef21b5a98638f2a6f7024be246b48dfe20a5fcd709a8a4b1a878ad567'
assert h(G) in t(V) and 'RESULT: PASS' in t(V) and t(V).count('| MATCH')==35
def put(p,data):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(data.encode() if isinstance(data,str) else data)
if __name__=='__main__':
 for n in range(1,30):
  p,dig=claims(G)['C%02d'%n]
  assert h(p)==dig
 for line in t(G).splitlines():
  if ' | line | ' in line:
   k,kind,path,no,cl=line.split(' | ')
   assert json.loads(cl[9:]) in t(T/path[3:]).splitlines()[int(no)-1]
 assert all(h(U/p)==v for p,v in json.loads(t(U/'FILES.json')).items())
 print('source ledger and 65 numeric members match',h(G),h(V))
