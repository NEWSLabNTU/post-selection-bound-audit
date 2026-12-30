from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[20]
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
 "7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "7715": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side_expected.json",
  "5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c"
 ],
 "7717": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/owner4.py",
  "40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7"
 ],
 "7749": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/HANDOFF_Q5.md",
  "bd02d3ceae7aa8eb85ca6a7af44c27f6b5ce4c3175b9efbb44d7338df4d81e37"
 ],
 "7750": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_Q5.txt",
  "f8a7d2167da300d8779d91787a05aefa4320f17e0fef5a44ef6a15bcf6176d6d"
 ],
 "7751": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CALL_Q5.txt",
  "f6761839481eb9f4d87e71c12351f95b33791f9a15c6db47b7c2226eaf033b06"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "7761": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",
  "58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
 ],
 "7762": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt",
  "1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7788": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/RECEIPT_ND_SIDE3_Q5.md",
  "f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170"
 ],
 "7789": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/CLAIMS_RECEIPT_ND_SIDE3_Q5.txt",
  "30dcd05dc0f5bc0e01d44b5056bf013f64b48cdadbccaf63c5fee548de44a7a2"
 ],
 "7792": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_check_12866_first.txt",
  "3ab5d0ec370ba8c447d429c39c29fd95fcce1e8d84133eeb642a19f7bb1d1f47"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for k,j in [(7788,7789),(7749,7750),(7761,7762)]:
    lines=pair(T/ref[str(k)][0],ref[str(k)][1],ref[str(j)][1])
    for n,line in enumerate(lines,1):
        if k!=7749:print(k,n,line)
for k in (7787,7786,7715,7717,7751,7752,7792,7015,7014):
    for n,line in enumerate(raw(k),1):
        if k in (7787,7786,7715,7717):print(k,n,line)
        if k==7792:
            for word in ('placement','identity','ValueError','Traceback','AssertionError','RuntimeError','frame','admission','scope'):
                if word in line:print('C7792 located',n,word)
print('RESULT: PASS')
