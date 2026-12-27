from pathlib import Path
from hashlib import sha256
import datetime,sys
P=Path(__file__).resolve().parent
print(datetime.datetime.now().astimezone().isoformat(),sys.version)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r8_THREE_TABLES.md","2ca6081111f830713aed896892dea94cc05ac7ca003e18c0dce864955de57f68"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_SPLIT_SLOPE_20261227.md","b59d933d62877e86964f39512d82c7c8bcaf241c37142b25bae87e8ef4a6b142"],["cl_mainline_private_20261226\\cl_dg_1227\\debt_ledger_check.py","79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f"],["cl_mainline_private_20261226\\cl_dg_1227\\debt_ledger_check.txt","206ab2e5e33819304d86066310b9389c04f26c983043691083b0df95619cc7e0"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"],["cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md",None],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\first.json",None],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json",None],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_private_20261226\\astar_r7_review_1227_01\\REVIEW_SPLIT_SLOPE_20261227.md","186871a1953bfa6cbf93fa31b41672bbe3b3d461573837d6d4e45237e8f84094"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md","97e2e39c26b6b80ad715c6141da6d88428b7831f2b3c529a5eb7096270a7cc16"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"],["cl_mainline_private_20261226\\astar_r7_review_1227_01\\trace.py","f4370b273a47ee3067882dc5f93fbab53a6800e9f6e6364c0e61d304826fb380"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i in (0,1,4,5,8,10,11):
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
    if i in (6,7):
        for refid in (4,5):
            print('source binding',refid)
            for n,l in enumerate(Path(files[refid][0]).read_text(encoding='utf-8-sig').splitlines(),1):
                if p.name in l or digest(p) in l: print(n,l[:340])
for p,ref in [(Path('cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),(Path('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'),'32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')]:
    print('tool',p,'actual',digest(p),'expected',ref);assert digest(p)==ref
for k in ('research-core','research-analysis'):
    print('skill',k,digest(Path.home()/'.codex'/'skills'/k/'SKILL.md'))
print('RESULT: PASS')