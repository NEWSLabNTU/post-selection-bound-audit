from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1902": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1903": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1937": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "2400": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 "2401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
  "ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"
 ],
 "2402": [
  "cl1329_keyan11/aux_nd_28j/HANDOFF_AUX_J.md",
  "e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f"
 ],
 "2403": [
  "cl1329_keyan11/aux_nd_28j/CLAIMS_HANDOFF_AUX_J.txt",
  "3b75710c68dfb4638399eb5953ee19fea52725a2b6336638166e8a88d181b52f"
 ],
 "2441": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "2443": [
  "cl1329_keyan11/aux_nd_28k/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2447": [
  "cl1329_keyan11/aux_nd_28k/records/verify_k.txt",
  "5a704536c42ece793108e07ce9192c9bd05c581c0f819def34decb620a5dad02"
 ],
 "2500": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md",
  "48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed"
 ],
 "2501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt",
  "ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c"
 ],
 "2502": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "2503": [
  "cl1329_keyan11/aux_nd_28k/CLAIMS_HANDOFF_AUX_K.txt",
  "62580952442ee52e3f7b46452de4bfe8f87e125db12955c8d96b16c54bbbc623"
 ],
 "2504": [
  "cl1329_keyan11/aux_nd_28k_pass/zero_pass.py",
  "00771a5e93a2fdc1502b92d43cd1b24019ae6c35bead9553b6fcd24322f31810"
 ],
 "2505": [
  "cl1329_keyan11/aux_nd_28k_pass/records/zero_pass.txt",
  "097043216796b7fe9e9f8d09ba3415689d49284c36358c14b296b7cbf768ee31"
 ],
 "2530": [
  "cl1328_wf_origin/aux_wf_28k/HANDOFF_WF_28K.md",
  "cd6267e3f183dc3ca71ded5e25b454c3398871814a06eb7702154bba7c0149af"
 ],
 "2531": [
  "cl1328_wf_origin/aux_wf_28k/CLAIMS_HANDOFF_WF_28K.txt",
  "89a9a241d97ce768303dfbcdbe4bb3994247fb9817f51a5922b11958afb549c3"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
tokens=('9767','9771','9772','科研（10）','科研(10)','科研十','科研（十）','科研(十)')
for i in [2400,2530,2402,2502]:
    rows=doc(i)
    print('source',ref[str(i)][0])
    for j,line in enumerate(rows,1):
        if line.startswith(chr(96)*3):break
        hit=[s for s in tokens if s in line]
        if hit or (i in (2400,2530) and ('A21' in line or '装载' in line or '受理' in line)):
            print(j,hit,line)
    print('body through',j-1)
print('RESULT: PASS')
