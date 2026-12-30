"""Verify historical references, then examine only previously reported pilot generator coefficients.
python -B -u pilot_detail.py. No student fit and no formal acceptance sample.
"""
from hashlib import sha256
from pathlib import Path
import fractions as fr,sys
import numpy as np
print(sys.version,np.__version__)
def sha(f):return sha256(f.read_bytes()).hexdigest()
fs=list(map(Path,["cl_mainline_private_20261226\\cl_dg_1227\\student_bar_check.py","cl_mainline_private_20261226\\cl_dg_1227\\student_paired.txt","cl_mainline_private_20261226\\cl_dg_1227\\student_inputs.txt","cl_mainline_private_20261226\\cl_dg_1227\\student_pick.txt","cl_mainline_private_20261226\\cl_dg_1227\\student_bar_charge.txt","cl_mainline_private_20261226\\cl_dg_1227\\student_width.txt","cl1329_keyan11\\mechanism_common_r16_synth_1228\\PLAN_R16.tsv","cl1329_keyan11\\mechanism_common_r16_synth_1228\\book16.py","cl1329_keyan11\\mechanism_common_r16_synth_1228\\HANDOFF_R16_READBACK_28B.md","cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md","cl_mainline_private_20261226\\cl_dg_1227\\student_paired.py","cl_mainline_private_20261226\\cl_dg_1227\\student_inputs.py","cl_mainline_private_20261226\\cl_dg_1227\\student_pick.py","cl_mainline_private_20261226\\cl_dg_1227\\student_bar_charge.py","cl_mainline_private_20261226\\cl_dg_1227\\student_width.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl253_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cl_mainline_private_20261226\\cl_dg_1227\\student_bar_keep.py","cl1329_keyan11\\mechanism_common_r16_synth_1228\\CLAIMS_HANDOFF_R16_READBACK_28B.txt","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_REGISTER_20261228_r3.txt"]))
for i,j in [(19,8),(20,9)]:
    print('adjacent',fs[i],'exists observed',fs[i].exists(),'expected True')
    r=fs[i].read_text(encoding='utf-8-sig')
    print('last',r.splitlines()[-1],'expected RESULT: PASS','matching digest',sha(fs[j]) in r,'expected True')
    assert r.splitlines()[-1]=='RESULT: PASS' and sha(fs[j]) in r
for f in fs:print('bind',f,sha(f))
for j,h in ((6,'bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097'),(7,'6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83')):
    print('plan binding',fs[j],'observed',sha(fs[j]),'expected',h)
    assert sha(fs[j])==h
m=3247//2; dim=36
beta=np.random.default_rng(7).standard_normal(dim);beta[0]=0;beta/=np.linalg.norm(beta)
total=0
for i in range(6):
    rng=np.random.default_rng([i,17]); X=rng.normal(size=(m,dim)); X[:,0]=1
    factor=X@beta
    count=int((factor<0).sum());total+=count
    print('old paired pilot',i,'negative multipliers among',m,'observed',count,'if lengths only expected 0 (diagnosis, not a pass condition)')
print('pilot negative direction',total,'out of',6*m,'share',total/(6*m))
# J=student bill, A=teacher contribution, positive ratio r in all batches.
Q=fr.Fraction
a=[Q(i+1) for i in range(20)]
d=[x*Q(2,5) for x in a]
c=[(sum(d)-x)/(sum(a)-y) for x,y in zip(d,a)]
print('leave-one-batch deduction, every batch has D/A=2/5. adjusted D',
      sorted(set(x-r*y for x,r,y in zip(d,c,a))),'expected [0]')
assert all(x==r*y for x,r,y in zip(d,c,a))
print('A and D fixed over windows in each batch gives unchanged zero on every paired draw')
print('RESULT: PASS')