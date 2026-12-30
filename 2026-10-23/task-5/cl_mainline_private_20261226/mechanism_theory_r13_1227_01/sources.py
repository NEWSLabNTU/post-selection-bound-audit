from pathlib import Path
from hashlib import sha256
import json,sys,numpy as np,scipy
print(sys.version,np.__version__,scipy.__version__)
paths=[["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"],["cl_mainline_private_20261226\\cl_dg_1227\\one_family_check.py","ebde1cfd3338569f5bea2508edad2d81b441a3bd1a1f857c00c8608f75777000"],["cl_mainline_private_20261226\\cl_dg_1227\\one_family_check.txt",None],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md",None],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\borrowed.py",None]]
for f,h in paths:
 p=Path(f); sig=sha256(p.read_bytes()).hexdigest()
 print('bind',f,sig)
 if h:
    print('expected',h,'seen',sig)
    assert h==sig
print("tail structure, field labels only")
j=json.loads(Path(paths[0][0]).read_bytes())
def show(tree,level,key):
 if isinstance(tree,dict):
    print(level,key, list(tree)[:28])
    if level<2:
       for k,child in list(tree.items())[:(25 if level==0 else 2)]:show(child,level+1,k)
 if isinstance(tree,list) and len(tree):
    print(level,key,"list",len(tree))
    if level<3:show(tree[0],level+1,"index0")
show(j,0,"top")
print('PASS')