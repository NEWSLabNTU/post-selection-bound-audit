from pathlib import Path
import sys
sys.path.insert(0,'cl1326_keyan10/work')
from provisionC import *
J=T/'cl_mainline_next_after1326_20261218/NEXT_KEYAN10_AFTER_CL1326_r2.md'
JV=J.with_name('CLAIMS_'+J.stem+'.txt')
N=T/'cl1327_keyan10'
Z=N/'work'
O=N/'coord'
F=T/'cl1327_wf_origin'
j=lambda n:claims(J)['C%02d'%n][0]
assert h(J)=='e7a3a04b8517b701d4027cd45fd2eb76caec3c7364cde0385a6f1d3cb3b953d8'
assert h(J) in t(JV) and 'RESULT: PASS' in t(JV) and t(JV).count('| MATCH')==27
import difflib
def change(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def diff(s,v,k):
 return ''.join(difflib.unified_diff(s.splitlines(True),v.splitlines(True),'old/'+k,'new/'+k))
