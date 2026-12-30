"""Local 28J identity checks, no transitive product access."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
here=Path(__file__).resolve().parent
t5=here.parents[3]
paths={int(i):x for i,x in {
 "1": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "2": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "3": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "4": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "5": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_and_pre_28j.json",
  "6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"
 ],
 "6": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28I.md",
  "b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed"
 ],
 "7": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28I.txt",
  "dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c"
 ],
 "8": [
  "cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "9": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 "10": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\HANDOFF_MTR_A17_A18_28I_R2.md",
  "946045f829f49837d0f47d577c3f5bf8e6e8fae09a57616c5f66bc61dcb039b0"
 ],
 "11": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\CLAIMS_HANDOFF_MTR_A17_A18_28I_R2.txt",
  "4f35611d9665f9212b237e2aaa5b967c1eae15e1412bd6bd8a3ac1374e6d7652"
 ],
 "12": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md",
  "65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0"
 ],
 "13": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_STOP_MTR_WOMD_28I.txt",
  "795bbec29118e85a2fee845d7557a6082eb828b87358a79dd6ad8685f11da3f7"
 ],
 "14": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ]
}.items()}
def eq(key,got,want):
    print(key,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def checked(path,h):
    eq(str(path)+' present',path.is_file(),True)
    b=path.read_bytes()
    eq(path.name,sha256(b).hexdigest(),h)
    return b
def bound(i):
    rel,h=paths[i]
    return checked(t5/rel,h)
def receipt(raw,h):
    lines=raw.decode('utf-8-sig').splitlines()
    eq('last',lines[-1] if lines else None,'RESULT: PASS')
    eq('bound',[x for x in lines if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
if __name__=='__main__':
    print(datetime.now().astimezone().isoformat())
    checked(Path(__file__),sys.argv[1])
    for i in (2,1,3,4,5,7,6,9,8,11,10,13,12,14):
        document=bound(i)
        if i in (2,7,9,11,13):
            receipt(document,paths[i-1][1])
        if i==3:
            active=[]
            for line in document.decode('utf-8-sig').splitlines():
                name,h=line.split()
                if name in ('research-core','research-analysis'):
                    checked(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
                    active.append(name)
            eq('release',sorted(active),['research-analysis','research-core'])
    checked(Path(__file__),sys.argv[1])
    print('IDENTITY PASS')
