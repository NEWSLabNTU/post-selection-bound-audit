# -*- coding: utf-8 -*-
from pathlib import Path
from hashlib import sha256
import json,sys
t=Path(__file__).resolve().parents[2]
docs=[
 [
  "cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md",
  "3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"
 ],
 [
  "cl_mainline_private_20261226\\ROUTE_AND_SPEED_20261226.md",
  "9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c"
 ],
 [
  "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\MAINLINE_BOARD_6_20261228_r6_2.md",
  "0d22d51d20fcd5f13efff9348c09371d63c77d8de85491b841e5794c5851b2d1"
 ],
 [
  "cl_mainline_board6_20261225\\MAINLINE_BOARD_6_20261226_r5.md",
  "219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506"
 ],
 [
  "cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_WOMD_MAIN_AND_CODEX_REVIEW_20261227.md",
  "7e5b2799d9b439439a65051784fecbbb15d2ca70be4f047c31d8e2f2cffb0bf1"
 ],
 [
  "cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md",
  "e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"
 ],
 [
  "cl_mainline_private_20261226\\four_tables_28g_review_1228_07\\REVIEW_28G_20261228.md",
  "8a9045db92122343c70c06f13348333a6a0b00de1292ba6021c38517b1df59aa"
 ],
 [
  "cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_FIXED_BUDGET_READING_20261228.md",
  "40dda5bb1b02544f54ed1f4b9bec16b9836156dac6cd0e370bbc2bb965452b90"
 ],
 [
  "cl_mainline_private_20261226\\mtr_womd_board_1227\\MTR_WOMD_MAIN_AND_HELD_20261227.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\mtr_womd_board_1227\\MTR_WOMD_MAIN_HELD_STATUS_20261227.md",
  ""
 ],
 [
  "cl_mainline_private_20261226\\mtr_womd_board_1227\\REVIEW_BASE_S_20261227.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28H_r2.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_STUDENT_AND_AUX_28C.md",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  ""
 ],
 [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ]
]
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
for i,(path,expected) in enumerate(docs,0):
    p=t/path
    cl=p.with_name('CLAIMS_'+p.stem+{0:'_3',5:'_2',16:'_2',17:'_2'}.get(i,'')+'.txt')
    print(i,'receipt',cl.name,'observed',cl.is_file(),'expected',True)
    if not cl.is_file():
        print('not using unverified secondary reference',p.name)
        continue
    v=cl.read_text(encoding='utf-8-sig').strip().splitlines()
    print(i,'last observed',v[-1],'expected RESULT: PASS')
    import re
    md=[x for x in v[:5] if 'sha256 after fill:' in x]
    assert v[-1]=='RESULT: PASS' and len(md)==1
    ref=md[0].split()[-1]
    if expected: print(i,'receipt md observed',ref,'expected',expected)
    assert not expected or ref==expected
    actual=digest(p)
    print(i,'bytes observed',actual,'expected',ref)
    assert actual==ref
    print('DOC',i,actual,digest(cl),len(p.read_text(encoding='utf-8-sig').splitlines()))
print('End of documented inputs')
