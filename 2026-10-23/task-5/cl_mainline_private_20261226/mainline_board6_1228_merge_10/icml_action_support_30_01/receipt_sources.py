import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
def pair(doc,expect=None,rec=None,pin=None):
    f=Path(doc)
    r=Path(rec) if rec else f.with_name('CLAIMS_'+f.stem+'.txt')
    test(str(r)+' exists',r.is_file(),True)
    if pin: test('receipt',sha(r),pin)
    lines=r.read_text('utf-8-sig').strip().splitlines()
    test('receipt last line',lines[-1],'RESULT: PASS')
    h=next(l.split(': ')[-1] for l in lines if l.startswith('draft sha256 after fill:'))
    if expect: test('pinned receipt binding',h,expect)
    test(str(f),sha(f),h)

pair("cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2","cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\CLAIMS_MAINLINE_BOARD_6_20261228_r7_4.txt")
pair("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt")
pair("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt")
pair("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt")
pair("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt")
pair("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md","35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES_3.txt")
pair("cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_30G_r2.md","c0856982a7cc1f068b6e5c31343e800a335a782ba0e144a9528fc3c375f37a8e","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_30G_r2.txt")
pair("cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ASSEMBLE_30M.md","6927b6c341bed873e34e52dab6e9479bc780ace175ef947629897526e5aa7334","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ASSEMBLE_30M.txt")
pair("cl_mainline_coord_resume_20261226\\takeover\\P12_REAL_ADMISSION_29Q6.md","679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_REAL_ADMISSION_29Q6.txt")
pair("cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md","44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5","cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt")
pair("cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md","7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861","cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt")
pair("cl_mainline_coord_resume_20261226\\takeover\\P09_ATTACH_30J.md","3164032fd3a14633d8c5cec22d68f1a6b771cf01a5b0cbed16328506e37ac499","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_ATTACH_30J.txt")