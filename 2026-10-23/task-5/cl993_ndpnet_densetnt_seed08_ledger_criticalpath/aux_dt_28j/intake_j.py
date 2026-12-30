"""28J ordinary bindings only. The board is the explicitly assigned historical version."""
from pathlib import Path
from hashlib import sha256
pairs = [
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_pre_28j.json",
  "6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28I.md",
  "b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28I.txt",
  "dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/HANDOFF_DENSE_28I_r2.md",
  "b7da1bf97d3674cebbf0d378a7dcae69f8ceb15a46dd206b9b633c5633934738"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/CLAIMS_HANDOFF_DENSE_28I_r2.txt",
  "6b04ea54b25573e1859e3c5a625b135bbc98ee99a0be8e5b2691f9ff4a3023ce"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/R1_READER_SPEC_R3_FROZEN.md",
  "90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166"
 ],
 [
  "cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
  "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79"
 ],
 [
  "cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md",
  "73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"
 ],
 [
  "cl436_womd_reader_implementation/code/womdr/step1a.py",
  "16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244"
 ],
 [
  "cl436_womd_reader_implementation/code/womdr/items18.py",
  "0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/spend_i.py",
  "a36d531ef16a46d79b6456e82a1329dc57b6511cf95de1f37cef5f9714cf77cf"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/peer_i.py",
  "b83583fb3c1f9af3b4dc741d39ee7b7ffddc5ff2d8cd33035c77d019fb598497"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/route10.py",
  "c5eebc09487dbfbea37bb8473b4559d1043c8d4d67edea7f0c4e43985bafe5f9"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28/ad2_join.py",
  "739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/index10.py",
  "242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w09_origin28/W09_W12_HANDOFF_28C_r3.md",
  "aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28d/A04_DENSE_28D.md",
  "f1cbd54bf12fa994e8191180198b8ed708ec1e2328994665f05a02e0094cd155"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
 [
  "cl_mainline_operations_20261222/DENSE_SUPPLEMENT_SCOPE_20261222_r3.md",
  "56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b"
 ]
]
def check(k,v,e):
    print(k, 'observed='+str(v), 'expected='+str(e),flush=True)
    if v!=e: raise ValueError(k)
for n in [1,0,*range(2,len(pairs))]:
    name,pin=pairs[n]
    b=Path(name).read_bytes()
    check(name,sha256(b).hexdigest(),pin)
    if n in (1,6,8,10):
        lines=b.decode("utf-8-sig").splitlines()
        check('claim_format',lines[1],'draft sha256 after fill: '+pairs[n-1][1])
        check('claim_state',lines[-1],'RESULT: PASS')
print('28J intake 26 bindings and 4 pairs')
