from pathlib import Path
import hashlib,sys
refs={"16":["cl_supp04_paired_futures_20261229\\fixtures.py","67f831191d5a04c4b8f47fd7d41eb616fab10cdafbfcb4e63760beaf8ac8b53e"],"17":["cl_supp04_paired_futures_20261229\\paired_b3.py","da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c"],"21":["cl_supp04_paired_futures_20261229\\base.py","c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa"],"25":["cl_supp04_paired_futures_20261229\\records\\b3\\coverage.txt","178c5d8476868e38e0a74602a8bb2455005d3b4218ec7fc8d3c64de9d7432174"],"27":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\selection_plan.md","f627a16e41fab09445832f3bf78e79f30b99733f05ad56bc1c9ace2030ca0e2e"],"28":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\skew_selection.py","57efc59e984e506af411b642e2fc5678a2c6b57ed9994044fc18e2168d41809f"],"32":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\lock.txt","95dbeb5e90edc002edeed854545631466f3bae21a23106e3e1ea5fbd11bf6954"],"34":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\started.txt","2a4954dd333b3e9cfe146d8f083445d42e8685c11647f5c0e5763b2626613793"],"35":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\skew.txt","a39d4f381162e23ffcbec5de44c219c604f589ed53a207a724e9cc12f07a152e"],"36":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\status.txt","da74e7a191496ae7a79c417eb0fb440d5126d296203f8e38d93414a9a76f0bc9"],"37":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261006.npz","b2029eae1d64b227f22aaba687c7da5db0d3a549931ea0bd88dbb5d66f8fcbf6"],"38":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261007.npz","47667af32b1093bb878aa3396759193260021d3ffa30c55422e0050aac015e46"],"39":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261008.npz","2d7ee5ef23ddfd0ae2d918d3549768247165b8a4c31ddc59e77ea9f1598b8543"],"40":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\paired.npz","05c83c97fde54102104dd381b26e9f579331fade9f8c1d00d370657098582baa"],"41":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\coverage_p.py","47ad74f786f3befb68da3a6a71468a63ff9a78cbbaa523ef8e7422f35ffc1b48"],"42":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\coverage.txt","3fed68ed1e8885314bdb22757118171c5f73dbd9d690a78780d87c281609c828"],"6180":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\fitcore.py","90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"],"6181":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\worker.py","15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"],"6182":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\inputs.py","9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"],"6184":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\plan.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],"8001":["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],"8002":["cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt","facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"]}
pairs=[[8001,8002]]
def eq(tag,x,y):
    print(tag,'observed',x,'expected',y)
    if x!=y: raise SystemExit(1)
def verify(i):
    p,h=refs[str(i)]
    eq(i,hashlib.sha256(Path(p).read_bytes()).hexdigest(),h)
    return Path(p)
for i,j in pairs:
    r=verify(j)
    ls=r.read_text('utf-8-sig').splitlines()
    eq(j,ls[-1],'RESULT: PASS')
    eq(j,ls[0].endswith(Path(refs[str(i)][0]).name),True)
    eq(j,ls[1].split(': ')[-1],refs[str(i)][1])
    verify(i)
for i in refs:
    if int(i) not in sum(pairs,[]): verify(i)
print('PASS files',len(refs),'claim pairs',len(pairs))

import numpy as np
print('numpy',np.__version__)
for k in ['37','38','39','40']:
    with np.load(refs[k][0],allow_pickle=False) as z:
        print(k,[(n,z[n].shape,z[n].dtype.str) for n in z.files])
