from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "8483": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "8484": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ],
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8531": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "8532": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8628": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/AB_A04_INPUTS_Q7.tsv",
  "984d728ef17eb1292482c98d0e93a461de6eb32076815077c6e9cc7f03fe7a74"
 ],
 "8900": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "8901": [
  "cl1329_keyan11/aux_30g/CLAIMS_HANDOFF_30G.txt",
  "a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba"
 ],
 "8914": [
  "cl_mainline_coord_resume_20261226/takeover/SOURCE_DUTY_30J.md",
  "a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820"
 ],
 "8915": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_SOURCE_DUTY_30J.txt",
  "0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692"
 ],
 "8973": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9014": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9015": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "9035": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/REQUEST_AB_A04_SOURCE_30J_r4.md",
  "d0c0224988f0d5be60a1a3ed6f3419e62ba1e709505bc4e58c2dbca1529e62a4"
 ],
 "9036": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/CLAIMS_REQUEST_AB_A04_SOURCE_30J_r4.txt",
  "3f3ea24544b427b24f3d8d0d3e6d970c45b429e61e98b862921140dc3cd4888f"
 ],
 "9037": [
  "cl1329_keyan11/direct_30e/records/a04_held_e.tsv",
  "b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca"
 ],
 "9038": [
  "cl_mainline_coord_resume_20261226/takeover/records/OWNER_W06_AB_30K.json",
  "f4d832f5750652c5aef8a55907a86e127f7196e9f43b97873a782c739eb111b5"
 ],
 "9053": [
  "cl1329_keyan11/aux_30g/request_ab_g.py",
  "fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84"
 ],
 "9065": [
  "cl1329_keyan11/aux_30g/READ_30G.tsv",
  "27e94954c99abe2b6dec62f7c5a516e5e4657e94dcadb24062d5a35bf7a86dad"
 ],
 "9075": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "9076": [
  "cl1329_keyan11/aux_30g/CLAIMS_HANDOFF_30G.txt",
  "a9e86e0cffaeb74cd408a710540f9328cc5c40d9c58d8b227559493d3a057cba"
 ],
 "9700": [
  "cl_mainline_coord_resume_20261226/takeover/W06_A24_SCOPE_30K.md",
  "de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286"
 ],
 "9701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_W06_A24_SCOPE_30K.txt",
  "a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9"
 ],
 "9702": [
  "cl1329_keyan11/a24_30k/zero_k.py",
  "e3227879c7f6abecd4a32dc5947c796b42329a5d0a1d7e614d539e759d5d2052"
 ],
 "9703": [
  "cl1329_keyan11/a24_30k/records/zero_k.txt",
  "0355ef5f31f0d7bf0857469ead3f57834b363008af6c11c26e2782abc39f2596"
 ],
 "9704": [
  "cl1329_keyan11/a24_30k/basis_a04_k.py",
  "8f5154859c5a62b337ecfe0c6ae968d184b5c72e2fdc013a808847013ae26b3c"
 ],
 "9705": [
  "cl1329_keyan11/a24_30k/records/basis_a04_k.txt",
  "0402af3b31368300907fd2265717be1cd1fcea42e075ab40fe87e989ab019dde"
 ],
 "9706": [
  "cl1329_keyan11/a24_30k/scope_a04_k.py",
  "220e448f40901e98c0f0d2bb6ff9f898d4839dd2e5a8f8aa03ecb6999f7e87b6"
 ],
 "9707": [
  "cl1329_keyan11/a24_30k/records/scope_a04_k.txt",
  "a4f0322202dc4ac036bb70022543330092234735dee680232410f451bd76f3a7"
 ],
 "9708": [
  "cl1329_keyan11/a24_30k/diag_k.py",
  "77be7fe644f4d1c37c05baf2d415671f44931983472ed7dde17875a33adcafb6"
 ],
 "9709": [
  "cl1329_keyan11/a24_30k/records/diag_k.txt",
  "3035a88ee17d6af94f20535899cd54372235ad430dadfece783adb32b54f4e37"
 ],
 "9713": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/REQUEST_AB_A04_ORIGIN_INTAKE_30G.md",
  "e6f445d66aeb678be6086e74b553eac671517f352d85deb3b45ad8c45f9ea96b"
 ],
 "9715": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/config.json",
  "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
 ],
 "9716": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py",
  "9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99"
 ],
 "9717": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py",
  "c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"
 ],
 "9718": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/adapters.py",
  "3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481"
 ],
 "9719": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py",
  "3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
 ],
 "9720": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9721": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "9722": [
  "cl1329_keyan11/aux_30g/HANDOFF_30G.md",
  "9454234e40fac493d634f1a6d3c6d9744c4ea6758cd9dd11de0276d9412c3f77"
 ],
 "9724": [
  "cl1329_keyan11/aux_30g/READ_30G.tsv",
  "27e94954c99abe2b6dec62f7c5a516e5e4657e94dcadb24062d5a35bf7a86dad"
 ],
 "9725": [
  "cl250_womd_eval_ledger_forward/prepare_inputs_cl250.py",
  "9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4"
 ],
 "9726": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/ab_a04_source_30g.py",
  "44add640e907ed744f13aecf73b07ca0b2134e366e911b4ac69f73de3926b1e2"
 ],
 "9728": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9733": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 "9734": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/census.py",
  "aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7"
 ],
 "9735": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/REPORT_CL436_FORMAL_TERMINAL_241.md",
  "7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a"
 ],
 "9736": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/CLAIMS_REPORT_CL436_FORMAL_TERMINAL_241.txt",
  "10b4fb3582312b14ad7b29fe7265ebd2056cb9bc72388817a7b86568fe3643ef"
 ],
 "9738": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/USER_RELEASE_RULING.md",
  "2dded6e09e298269b8f8201baa25b12e10b72e3b0c8c3ef1b8c4f405922044ef"
 ],
 "9739": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9740": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ],
 "9741": [
  "cl1329_keyan11/a24_30k/repair_reason_k.txt",
  "76abb9095c105647594c0735b575eaed644ed31fd3226db14cd03c36c1c8d023"
 ],
 "9742": [
  "cl1329_keyan11/a24_30k/scope_a04_k.diff",
  "70782f8f77e219d3c99498622df473e1c2050259d42642c5bbaa7aeef67a1df9"
 ],
 "9743": [
  "cl1329_keyan11/a24_30k/scope_a04_k_e.py",
  "357bbc5eeade05971d4a94881b7eaabe58cc2e25c59cc2377c1321ef6af585a7"
 ],
 "9744": [
  "cl1329_keyan11/a24_30k/records/scope_a04_k_e.txt",
  "7e1dcbde84051926c2718fc86eea58dae85f818499e25defc977a058dd1df570"
 ],
 "9745": [
  "cl1329_keyan11/a24_30k/writers_k.py",
  "12a4491bb35e0f151172eb76e3caac876b3bcb5d3b5e65a0943d15577a533bbf"
 ],
 "9746": [
  "cl1329_keyan11/a24_30k/records/writers_k.txt",
  "96a1e89d470c3ff2f098887be70bd284d0fb1907d68146bf2ffa1823a42c6271"
 ],
 "9747": [
  "cl250_womd_eval_ledger_forward/window_candidates_cl250.py",
  "2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a"
 ],
 "9748": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py",
  "01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4"
 ],
 "9749": [
  "cl1329_keyan11/a24_30k/actual_k.py",
  "5558f30166032e19e62828079acf8e0677b6b72f431764a809b5f379aa665d52"
 ],
 "9750": [
  "cl1329_keyan11/a24_30k/records/actual_k.txt",
  "aebec9689f40c8a14bf1d17069d77dc1ed7a525024bf1e200a13ff0904b6ae0f"
 ],
 "9751": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/preflight.py",
  "91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f"
 ],
 "9752": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/__init__.py",
  "4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee"
 ],
 "9753": [
  "cl1329_keyan11/a24_30k/proof_scope_k.py",
  "a7073df8e9afce7f78c3443ea40150c0d85b9c77eb02e154610a15de8d03d2e0"
 ],
 "9754": [
  "cl1329_keyan11/a24_30k/records/proof_scope_k.txt",
  "bd671140f897869889f48576944b2b5ce562d9e9439e967811a935a934c82432"
 ],
 "9755": [
  "cl1329_keyan11/a24_30k/ab_all_30k.py",
  "14b2b91f27b1d22d5d95c5e6f5224aaeee82cdf3b22579ce19ce1186d35fe80b"
 ],
 "9756": [
  "cl1329_keyan11/a24_30k/check_k.py",
  "bcd908d47b04ba441b0823468fe3e8d1d86a9466accec37f6f1b8ed485d9cf4a"
 ],
 "9757": [
  "cl1329_keyan11/a24_30k/gate_k.py",
  "1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89"
 ],
 "9758": [
  "cl1329_keyan11/a24_30k/PLAN_A04_K.md",
  "5853abecda4c4fb7697b3404a66a9af6eb477aba220425071f67e5b5307b4bd9"
 ],
 "9759": [
  "cl1329_keyan11/a24_30k/CLAIMS_PLAN_A04_K.txt",
  "e5deefb4e1d93337e85ca1666501aa6022982c389664877c5884bd7de5d0492f"
 ],
 "9760": [
  "cl1329_keyan11/a24_30k/records/gate_plan_k.txt",
  "02c02d6c81f0835fd6358ac2d1baeb37a851d50a8af41b5162052a6fe560506b"
 ],
 "9761": [
  "cl1329_keyan11/a24_30k/records/check_k.txt",
  "6d3865af1bf7eb60e76f1558161f54d841d6603c135df06e6590a663fa459f13"
 ],
 "9762": [
  "cl1329_keyan11/a24_30k/records/session_k.json",
  "0ef0fca0b74b9b1add844575698d15e08bba70ab31bc096f8f3b5e34a665c296"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

import json,re
rec=json.loads('\n'.join(raw(9762)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c583-1c19-7a13-99e0-3a71882c0b1c'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in items)),len(items))
print('source',rec['source'],'pages',len(p),'scope 1 to',len(items))
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(items,1):
    if it['type']=='fileChange':
        for change in it['changes']:
            edits+=1
            name=Path(change['path'])
            kind=change['kind']['type']
            if kind!='add' or it['status']!='completed' or not (name.parent in (D,R) or any(name==T/path for path,_ in ref.values())):other.append((i,kind))
            print('patch',i,it['id'],kind,it['status'],name.relative_to(T))
            opened.add(name.name)
        continue
    cmds+=1
    cmd=it['command'].split(' -Command ',1)[-1]
    matches=re.findall(rx,cmd)
    if matches:bad.append((i,matches))
    if it['exitCode']!=0 or it['status']!='completed':rc.append([i,it['exitCode']])
    if 'Out-File' in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):other.append((i,'output'))
    hits=sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',cmd)))
    opened.update(Path(z).name for z in hits)
    print('cmd',i,it['id'],it['exitCode'],hits,matches)
print('scanner totals',cmds,'commands',edits,'additions','expected local only')
print('nonzero indices',rc)
ck('30K first retained engineering error only',rc,[[16,1]])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))



ck('capture size',(len(p),len(items),cmds,edits),(2,69,55,14))
ck('ends at collector','pages_j.js' in items[-1]['command'],True)
print('task event span',1,69,'all captured commands scanned')
for i,j in [[9703,9702],[9705,9704],[9709,9708],[9744,9743],[9746,9745],[9750,9749],[9754,9753],[9760,9757],[9761,9756]]:
    lines=raw(i)
    h=ref[str(j)][1]
    ck('before '+str(i),lines[0],'before observed '+h+' expected '+h)
    ck('after '+str(i),lines[-2],'after observed '+h+' expected '+h)
    ck('archive exit '+str(i),lines[-1],'exit observed 0 expected 0')
    ck('invocations '+str(i),sum(('python -B -X utf8 '+Path(ref[str(j)][0]).name+' ') in it.get('command','') for it in items),1)
first=raw(9707)
old=ref['9706'][1]
ck('old tool before',first[0],'before observed '+old+' expected '+old)
ck('old tool after',first[-2],'after observed '+old+' expected '+old)
ck('old tool rc',first[-1],'exit observed 1 expected 0')
ck('file-key error',first[-3],"KeyError: '9728'")
ck('initial invocation','python -B -X utf8 scope_a04_k.py ' in items[15]['command'],True)
ck('one failed command',sum('python -B -X utf8 scope_a04_k.py ' in it.get('command','') for it in items),1)
for k,(path,h) in ref.items():
    i=int(k)
    role='背景'
    for rr,nums in {"工具":[3295,3296,3479,9702,9704,9706,9708,9742,9743,9745,9749,9753,9756,9757],"前提 R1":[7012,7013,9700,9701,9703,9705,9038,8914,8915,8483,8484,9035,9036,9037,8900,8901,9754],"前提 R2":[8973,9713,9715,9716,9717,9718,9719,9720,9721,9725,9726,9734,9744,9746,9747,9748,9750,9751,9752,8531,8532,8530,8628,9053,9015,9755],"前提 R3":[9707,9709,9741,9758,9759,9760,9761,9762]}.items():
        if i in nums:role=rr
    put(k,role,'public administration or named local program',path,h)
for it in items[:0]:
    if it['type']=='commandExecution':
        for label in sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',it['command']))):
            put('other','背景','prior local step, outside current statements',label,it['id'])
for line in raw(9703):
    if line.startswith('version '):
        _,n,h=line.split()
        put(n,'前提 R1','07 release','skills/'+n+'/SKILL.md',h)
for x,y in [('audit_30k.py','工具'),('records/audit_30k.txt','前提 R4'),('records/audit_30k.tsv','前提 R4'),('HANDOFF_A04_K.md','背景'),('CLAIMS_HANDOFF_A04_K.txt','工具'),('records/gate_handoff_k.txt','工具')]:
    put('tail',y,'post-capture supplement',(D/x).relative_to(T),'see handoff and gate')
put('local','工具','PowerShell, V8, Python and imported libraries','no station','30K only - tools and artificial program, no site or real input')
q=R/'audit_30k.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('After snapshot: collector hash, capture filing, scan, handoff, local receipt check. No real input.')
print('RESULT: PASS')
