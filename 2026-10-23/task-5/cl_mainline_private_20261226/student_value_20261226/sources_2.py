from pathlib import Path
from hashlib import sha256
import sys
print(sys.version,'steps 0 and provenance; SHA-256; no private observations')
sources=[
 [
  "cl_mainline_threeway_20261226/JUDGEMENT_CODEX_SAME_PRIOR_TESTS_20261226.md",
  "adff147698aad275d273eb6efc6e47b495d760d048ee7ed09f46e0cc0cc4a304"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md",
  "d6b68d69092fa996b254358cff3eb0d5f82fc554fb43e469fb4761f4a883f0b5"
 ],
 [
  "cl_mainline_private_20261226/menu_value_20261226/PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md",
  "da31f69e4f63f1ce800468736a733bae32d3e18954d724dd02646d6c8829cc1e"
 ],
 [
  "cl_mainline_threeway_20261226/JUDGEMENT_CODEX_OWN_MENU_AND_FALLBACK_20261226.md",
  "c2aa2c259f5738cb92cc342b9a17ddd195eb758730b93e42443c9ec32f4be81f"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md",
  "8c8d744fc0e59f1bb6d6cfa644ed0bf8aef648012b5bac7f277ea06035965489"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 [
  "cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md",
  "3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"
 ],
 [
  "cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt",
  "c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"
 ],
 [
  "cl_mainline_owner_20261226/OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt",
  "b487d69bb9f3bfb0375aff466fbc36ac4c3b4a1e9b37c94ae39bb5f28a6fd7b6"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py",
  "cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"
 ],
 [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md",
  "ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"
 ],
 [
  "cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 [
  "cl1329_keyan11/b2_1226/make_b3_tables_03.py",
  "138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0"
 ],
 [
  "cl1329_keyan11/b2_1226/look_item4b_02_done.txt",
  "ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md",
  "b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d"
 ],
 [
  "cl_mainline_private_20261226/menu_value_20261226/records/compare.txt",
  "a4315a710839db45f985d317c95877f6032cea373a19b47b56f558d8c3d3c967"
 ],
 [
  "cl_mainline_private_20261226/menu_value_20261226/records/swap.txt",
  "3bfc9745b0fa825ac31b5e5929c8961b6591a5f455eaa809d57ed925a5f671d8"
 ],
 [
  "cl_mainline_private_20261226/menu_value_20261226/records/bounds.txt",
  "069e2996d909bed316a577505822df449e813661473053b6e3e4a710f5d1130a"
 ]
]
for n,(path,expected) in enumerate(sources,1):
    f=Path(path)
    if n<=3:
        rc=f.with_name('CLAIMS_'+f.stem+'.txt')
        if n==2:rc=rc.with_name(rc.stem+'_2.txt')
        print(n,'adjacent',rc,'observed',rc.exists(),'expected True')
        if not rc.is_file(): raise SystemExit(1)
        t=rc.read_text(encoding='utf-8-sig').strip()
        print(n,'last observed',t.splitlines()[-1],'expected RESULT: PASS','digest present observed',expected in t,'expected True',expected)
        if t.splitlines()[-1]!='RESULT: PASS' or expected not in t:raise SystemExit(2)
    a=sha256(f.read_bytes()).hexdigest()
    print(n,path,'observed',a,'expected',expected)
    if a!=expected:raise SystemExit(3)
for name in ('research-core','research-analysis'):
    f=Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'
    print(name,sha256(f.read_bytes()).hexdigest(),'identity only')
print('RESULT: PASS')