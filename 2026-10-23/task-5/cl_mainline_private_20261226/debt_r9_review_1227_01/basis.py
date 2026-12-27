from pathlib import Path
from hashlib import sha256
import datetime,sys
P=Path(__file__).resolve().parent
print(datetime.datetime.now().astimezone().isoformat(),sys.version)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md","bce8b8ab218a8257831f777595833151caaa405fa667bd7c48ca9b94ccb452ce"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_DEBT_20261227.md","c828bc63a85a9bff247bb6e7a964c936af8b7c1f5e3d433543380deb8978b451"],["cl_mainline_private_20261226\\cl_dg_1227\\chain_and_floor_check.py","38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c"],["cl_mainline_private_20261226\\cl_dg_1227\\chain_and_floor_check.txt","a968b54ce7f7e5325c6ea29b6f0f62c63af83e2d622a02528fc3e461d764c1fd"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\REVIEW_DEBT_AND_MTR_20261227_r2.md","703a224593c15d9b3c790f4f096d3c1547b8867504f699330ecded0be9400d2e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r8_THREE_TABLES.md","2ca6081111f830713aed896892dea94cc05ac7ca003e18c0dce864955de57f68"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\list.py","5bacc1ffe36a5e2dce15ad6c7963e031b94ffc224e0c553d7fbaff855cd7698c"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\records\\list.txt","1d1a48d99bc448cfc13c0d44e4a887dadea49d49914479f97c6d65fa2a069032"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\dependence.py","238f26ba7444b705a148969eb36f0bc626a01fba4b650c07bb9813cdac28e8cb"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\records\\dependence.txt","18744dd1bd2231d3bd408687ff8728d7a235496b82fb9aca4f79f65cd9dc03b9"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\records\\mtr.txt","596399565c6ec01aae800ea762458a305de8f3c0f8ff7d8b4fe58c6f90a9729b"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\trace.py","b5d4b6d40f6aadab2e3ef91f40a9fd86b7151da258f7322dfc4bc8215a4a4f2b"],["cl_mainline_private_20261226\\debt_r8_review_1227_01\\records\\repair_two_refs.txt","df12477d47dfd1fe8b266190f039a386a4563fd00b4ca88390decdd9156211e0"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i in (0,1,4,5,6):
        matches=[]
        for j in range(1,12):
            r=p.with_name('CLAIMS_'+p.stem+('' if j==1 else '_'+str(j))+'.txt')
            if r.is_file():
                h=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+(ref or digest(p)) in h:matches.append((r,h[-1]))
        print(i,'expected paired matching RESULT: PASS, actual',matches)
        assert matches and matches[-1][1]=='RESULT: PASS'
        print('receipt',digest(matches[-1][0]))
    print('observed',i,p,digest(p),'expected',ref or 'owner path, digest only, see sources below')
    if ref:assert digest(p)==ref
    print("lines",len(p.read_bytes().splitlines()))
for p,ref in [(Path('cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),(Path('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'),'32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')]:
    print('tool',p,'actual',digest(p),'expected',ref);assert digest(p)==ref
for k in ('research-core','research-analysis'):
    print('skill',k,digest(Path.home()/'.codex'/'skills'/k/'SKILL.md'))
print('RESULT: PASS')
