from pathlib import Path
import sys
X=Path(__file__).resolve().parents[1]
V=X/'work'
sys.path.insert(0,str(X.parent/'cl1312_keyan10/work'))
from c12 import *
F13=T/'cl_mainline_after_cl1312_20261216/FOLLOWUP_CL1312.md'
R13=F13.with_name('CLAIMS_FOLLOWUP_CL1312.txt')
def q(i):return claims(F13)['C%02d'%i][0]
M=p(7).parent.parent/'cl1312_139'
def verify13():
 from closed12 import fullcheck
 assert h(F13)=='81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493'
 assert h(R13)=='d85bee0dd03977d1d6c2b23caf0dbc090934fe64b3c39e0be5f9dc8929746c85'
 fullcheck(F13)
 fullcheck(q(1))
