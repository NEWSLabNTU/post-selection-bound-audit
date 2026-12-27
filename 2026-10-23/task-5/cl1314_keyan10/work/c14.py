from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'cl1313_keyan10/work'))
from c13 import *
Y=T/'cl1314_keyan10'; U=Y/'work'; F14=T/'cl_mainline_next_after1313_20261216/NEXT_KEYAN10_AFTER_CL1313.md';R14=F14.with_name('CLAIMS_'+F14.stem+'.txt'); z=lambda i:claims(F14)['C%02d'%i][0]
E=next(T.glob('cl418*'))/'out/AMENDMENT_01_SPEC_CL306_v0_2.md';A=next(T.glob('cl168*'))/'cl168_cross.py';L=next(T.glob('cl176*'))/'cl176_cross.py';WF=next(T.glob('cl428*'))/'WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md';G=X/'wf/readers39';RS=T/'cl1312_wf_restricted_handoff'

def verify14():
 from closed12 import fullcheck
 assert h(F14)=='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be'
 assert h(R14)=='b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e'
 fullcheck(F14)
