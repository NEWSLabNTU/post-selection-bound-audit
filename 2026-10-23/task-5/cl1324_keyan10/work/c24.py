import sys,ast,json
from pathlib import Path
sys.path.insert(0,'cl1323_keyan10/work')
from c23 import *
p23=P; b23=B
P=T/'cl1324_keyan10';B=P/'work'; F=T/'cl_mainline_next_after1323_20261218/NEXT_KEYAN10_AFTER_CL1323.md'; R=F.with_name('CLAIMS_'+F.stem+'.txt')
def q(i):return claims(F)['C%02d'%i][0]
D=dd/'cl1323_dense/b3'; hp=T/'cl1323_hp_origin';wf=T/'cl1323_wf_origin'
