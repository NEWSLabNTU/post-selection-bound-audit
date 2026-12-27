from pathlib import Path
import sys,ast,hashlib,json,math
sys.path.insert(0,'cl1324_keyan10/work')
from checkdoc24 import *
Y=T/'cl1326_keyan10'
X=Y/'work'
D=P/'dense'
U=D/'numeric_a02_r2'
G=T/'cl_mainline_next_after1325_20261218/NEXT_KEYAN10_AFTER_CL1325.md'
V=G.with_name('CLAIMS_'+G.stem+'.txt')
g=lambda n:claims(G)['C%02d'%n][0]
assert h(G)=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
assert h(G) in t(V) and 'RESULT: PASS' in t(V) and t(V).count('| MATCH')==30
def put(p,data):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(data.encode() if isinstance(data,str) else data)
import datetime,os,re
R25=T/'cl1325_keyan10'
W=T/'cl1326_wf_origin'
C=Y/'coord'
H=Y/'hp'
A=T/'cl1324_wf_origin'
if __name__=='__main__':fullcheck(G)
