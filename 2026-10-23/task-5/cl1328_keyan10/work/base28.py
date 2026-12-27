import sys
sys.path.insert(0,'cl1327_keyan10/work')
from base27 import *
A=T/'cl_mainline_next_after1327_20261218/NEXT_KEYAN10_AFTER_CL1327.md'
B=T/'cl1328_keyan10'
L=B/'work'
R=B/'wf'
q=lambda i:claims(A)['C%02d'%i][0]
assert h(A)=='feebbc708148b71600cda9e39ad79acef692a1885104bbed8a8fa742fc25b8d2'
assert 'RESULT: PASS' in t(A.with_name('CLAIMS_'+A.stem+'.txt'))
