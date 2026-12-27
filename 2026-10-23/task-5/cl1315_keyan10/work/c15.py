import sys,os,hashlib,json
from pathlib import Path
T=Path.cwd()
sys.path.insert(0,str(T/'cl1314_keyan10/work'))
from c14 import *
from closed12 import fullcheck
P=T/'cl1315_keyan10'; B=P/'work'; F=T/'cl_mainline_next_after1314_20261217/NEXT_KEYAN10_AFTER_CL1314_r2.md'; R=F.with_name('CLAIMS_'+F.stem+'.txt')
q=lambda i:claims(F)['C%02d'%i][0]
dot=T/'cl1314_dot_takeover_20261217'; dw=T/'cl1314_wf_preO_dot'; dd=q(29).parent.parent
