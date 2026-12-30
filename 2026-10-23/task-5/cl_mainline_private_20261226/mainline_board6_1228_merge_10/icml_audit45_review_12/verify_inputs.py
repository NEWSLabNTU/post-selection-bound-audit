from pathlib import Path
import hashlib
import sys
print('Python',sys.version)
files={"0":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29N_r2.md","149855fc4b37995d85723691d037f13c3617ce9b6df3ed52a6f4e581256f063e"],"1":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29N_r2.txt",""],"6130":["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md","44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"],"6131":["cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt","4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d"],"6132":["cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md","7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"],"6133":["cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt","81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5"],"6134":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md","2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5"],"6135":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.txt","3f74cb1ae09957c30ae242c3d6f18e6578a2572d12a2576cab3a0052cface469"],"6136":["cl_mainline_coord_resume_20261226\\takeover\\records\\signed_heldout_29n.json","30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"],"6180":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\fitcore.py","90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"],"6181":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\worker.py","15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"],"6182":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\inputs.py","9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"],"6183":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\launch241.py","4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7"],"6184":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\plan.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],"6185":["cl1330_keyan10\\wf\\WF241_RECEIPT_r2.md","612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce"],"6196":["cl_mainline_coord_resume_20261226\\takeover\\P12_BUDGET_29N.md","60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"],"6197":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_BUDGET_29N.txt","f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"],"6198":["cl_mainline_coord_resume_20261226\\p09_reader_29h\\edge_29h\\29i\\29n\\next_n\\HANDOFF_P09_ORIGIN_NEXT_N.md","6715dcde0756b1e149597f58cf0035d162ac09efa404fc22c35b53def543342b"],"6199":["cl_mainline_coord_resume_20261226\\p09_reader_29h\\edge_29h\\29i\\29n\\next_n\\CLAIMS_HANDOFF_P09_ORIGIN_NEXT_N.txt","6090dfa9f757e400fe9970fcbdb6eea7b09f708da33ae57db077c88408de9203"],"6201":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\supervisor.py","256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476"],"6204":["cl_supp04_paired_futures_20261229\\next_n\\HANDOFF_50II_29N.md","7377b71193626f8708987ba003d58bfd664568ec4556f94af12b72617ac076b0"],"6205":["cl_supp04_paired_futures_20261229\\next_n\\CLAIMS_HANDOFF_50II_29N.txt","0d0d8e51b2e3a3b3e8a308c84fb3243b5f373442d0a1d5841b0f23f4fa0a4404"]}
def check(q,obs,exp):
    print(q,'observed',obs,'expected',exp)
    assert obs==exp,q
def bound(k):
    f,e=files[str(k)]
    p=Path(f)
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    if e: check(f,h,e)
    else: print('given receipt; recorded for audit',f,h)
    return p
for a,b in [[0,1],[6196,6197],[6130,6131],[6132,6133],[6134,6135],[6204,6205],[6198,6199]]:
    c=bound(b).read_text(encoding='utf-8-sig').splitlines()
    check(str(b)+' last',c[-1],'RESULT: PASS')
    check(str(b)+' document',[i.split(': ',1)[1] for i in c if i.startswith('draft sha256 after fill: ')],[files[str(a)][1]])
    p=bound(a)
for a in [6136,6180,6181,6182,6183,6184,6185,6201]:bound(a)
print('7 document and receipt pairs, 8 local records or program files. No study inputs.')
print('RESULT: PASS')