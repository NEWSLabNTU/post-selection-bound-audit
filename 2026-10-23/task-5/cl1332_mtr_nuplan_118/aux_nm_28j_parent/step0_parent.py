"""28J NM. Only listed PC inputs and the active skill files."""
from pathlib import Path
import hashlib,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_READBACK_CLASS_28J.md",
  "2f88e1212091f575e03c661ced99cd93eb17c3a47fbffd118908bffab3786789"
 ],
 "C3601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt",
  "3902074ac892f5674d11480b51232d0a6aee5d0a5a4b31afeab9e3e81b6e9365"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3452": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/accept_j.txt",
  "d83a6c4c378f6fc755dc432efa102ee357c339b373cbcf191b0b23746fd13953"
 ],
 "C3420": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/nm10_j.py",
  "c6c5e9241e87eb6f111e2ed37498dc85459e42809eec62645ff8283b32df7249"
 ],
 "C3450": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/PLAN_NM10_28J.md",
  "b310eb374be969c0fd1ad198d38a6d0d8d4b9bffee7d10b062377126b2c71116"
 ],
 "C3451": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_PLAN_NM10_28J.txt",
  "66659b2bc5077b9656db9ff87ee3538e88676857042c91f108ca167545d5b0b1"
 ],
 "C3421": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/accept_j.py",
  "3493f8e2e6af9f1279635702ae68a34d716c51c0d9e45580404201cbe9702682"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=False)
with (W/'records/step0_parent.txt').open('x',encoding='utf-8') as out:
    def eq(k,a,b):
        print(k,'observed',a,'expected',b,file=out,flush=True)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        read(d)
    pair('C3600','C3601')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    for k in ('C27','C1800','C3452','C3420','C3421'):read(k)
    pair('C3450','C3451')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('28J NM. Nine files, including two pairs. No nested targets.',file=out)
print('28J NM step zero complete')
