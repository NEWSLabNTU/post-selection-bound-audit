"""Validate the two allowed edits against the original bytes. No imports of the candidate."""
import hashlib,sys,difflib
from pathlib import Path
W=Path(__file__).resolve().parent
P={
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
 ],
 "C3300": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "C3301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "C3401": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/step0_j.txt",
  "296540e49cbfba9e01b9bb101a1c05cf5695d11be03708d3d8f51b64d974e917"
 ],
 "C3417": [
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py",
  "0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9"
 ],
 "C3503": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/records/diagnose_p5_j.txt",
  "24a5dd89d4a6601d3835cdc9d46cf252deb251060e0dfc337edf06fa7749f9e9"
 ],
 "C3602": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/step0_parent.py",
  "bb6688b71b7430fdf71223955b897439692f21a3ead78fcf99c01f074760504e"
 ],
 "C3603": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/records/step0_parent.txt",
  "cf025939d9c245a4d885013268c999327486e53f8c5c4aae39490476ad298201"
 ],
 "C3604": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/parent_change.txt",
  "067ddbba459816e4d11f939329dfb4b29791d6277366031cfe0bfa7c4c5ffaaf"
 ],
 "C3605": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py",
  "f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb"
 ],
 "C3606": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/accept_parent.py",
  "75e1c9007bcf47f523694a45d1e37051b335d059b567003e420edcc8cc1062cc"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/diff_parent.txt').open('x',encoding='utf-8') as f:
    def eq(k,x,y):
        print(k,'observed',x,'expected',y,file=f,flush=True)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    B={}
    for k,(p,h) in P.items():
        B[k]=(W.parents[1]/p).read_bytes()
        eq(k+' '+p,sha(B[k]),h)
    for doc,rc in (('C3600','C3601'),('C3450','C3451'),('C3300','C3301')):
        text=B[rc].decode('utf-8-sig').splitlines()
        eq(rc+' last',text[-1],'RESULT: PASS')
        eq(rc+' filled',[x for x in text if x.startswith('draft sha256 after fill:')],
           ['draft sha256 after fill: '+sha(B[doc])])
    def compare(old,new,edits,linenumbers):
        b=B[old]
        for a,c in edits:
            eq(old+' exact occurrence '+str(a),b.count(a),1)
            b=b.replace(a,c)
        eq(new+' all original bytes except specified edits',sha(B[new]),sha(b))
        src=B[old].decode().splitlines(keepends=True)
        dst=B[new].decode().splitlines(keepends=True)
        touched=[z+1 for tag,i,j,_,_ in difflib.SequenceMatcher(None,src,dst,autojunk=False).get_opcodes()
                 if tag!='equal' for z in range(i,j)]
        eq(new+' affected old lines',touched,linenumbers)
        return ''.join(difflib.unified_diff(src,dst,P[old][0],P[new][0],n=2))
    a=compare('C3420','C3605',[
        (b"        require(needs == [job.task] and done.get('pass') is True and same(done['rc'],0)",
         b"        require(needs == [job.task], 'READBACK_ARGS')\n        require(done.get('pass') is True and same(done['rc'],0)")],[237])
    t=compare('C3421','C3606',[
        (b"NEW = W/'nm10_j.py'",b"NEW = W/'nm10_parent.py'"),
        (b"PLAN = W/'PLAN_NM10_28J.md'",b"PLAN = W/'PLAN_NM10_PARENT_28J.md'"),
        (b"RECEIPT = W/'CLAIMS_PLAN_NM10_28J.txt'",b"RECEIPT = W/'CLAIMS_PLAN_NM10_PARENT_28J.txt'"),
        (P['C3420'][1].encode(),P['C3605'][1].encode()),
        (b"records/accept_j.txt",b"records/accept_parent.txt")],[10,11,12,14,239])
    with (W/'records/parent.diff').open('xb') as out:out.write((a+t).encode())
    eq('unchanged checks and assertions lines 16-238',
       B['C3421'].splitlines()[15:238]==B['C3606'].splitlines()[15:238],True)
    eq('first output',sha((W.parents[1]/P['C3452'][0]).read_bytes()),P['C3452'][1])
    pin()
print('Version-only harness and one parent split verified')
