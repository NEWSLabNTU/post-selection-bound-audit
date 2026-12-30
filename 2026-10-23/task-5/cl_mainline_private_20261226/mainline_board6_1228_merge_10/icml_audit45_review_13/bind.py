from pathlib import Path
import hashlib, re, json, sys
pairs=[
 [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29P.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29P.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29P_UPDATE01_r2.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29P_UPDATE01_r2.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_CL131_A_RELEASE_29P.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_CL131_A_RELEASE_29P.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_CONTACT_29P.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_CONTACT_29P.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_LOCAL_GAPS_29P.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_LOCAL_GAPS_29P.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\ASK_P09_CG_DEV_ONLY_29O_r3.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_PREP_AFTER_DECISION_29O.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_OWNER_BRIDGES_29P.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_OWNER_BRIDGES_29P.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_SOURCE_ORDER_29O.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_JOURNAL_JOIN_29O.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_JOURNAL_JOIN_29O.txt",
  ""
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29O_r2.md",
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29O_r2.txt",
  ""
 ],
 [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md",
  "cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES_3.txt",
  "35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a"
 ],
 [
  "cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md",
  "cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\CLAIMS_MAINLINE_BOARD_6_20261228_r7_4.txt",
  "456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"
 ],
 [
  "cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md",
  "cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt",
  "7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
 ],
 [
  "cl_mainline_mtr_nuplan_heldout_20261225\\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
  "cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt",
  "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
 ],
 [
  "cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md",
  "cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.txt",
  "2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5"
 ]
]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(item, val, exp):
    print(item, 'observed',val,'expected',exp)
    if val!=exp: raise SystemExit(1)
if __name__=='__main__':
    print(sys.version)
    for i,(path,rec,h) in enumerate(pairs):
        p=Path(path)
        r=Path(rec)
        print(i,r,'sha',sha(r) if r.is_file() else '-')
        check('receipt',r.is_file(),True)
        ls=r.read_text('utf-8-sig').splitlines()
        check('result',ls[-1],'RESULT: PASS')
        check('source',ls[0].endswith(p.name),True)
        bind=next(l.split(': ')[-1] for l in ls if l.startswith('draft sha256 after fill:'))
        if h: check('binding',bind,h)
        check('sha',sha(p),bind)
    roster=Path(r'cl_mainline_coord_resume_20261226\takeover\records\ROSTER_29P_01.tsv')
    print(roster,sha(roster))
    for path,rec,h in pairs[:4]:
        for line in Path(rec).read_text('utf-8-sig').splitlines():
            if roster.name in line and ' sha ' in line:
                check('roster',sha(roster),line.split(' expected ')[1].split()[0])
    print('PASS',len(pairs),'pairs')
