from pathlib import Path
from hashlib import sha256
import datetime,sys
P=Path(__file__).resolve().parent
print(datetime.datetime.now().astimezone().isoformat(),sys.version)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md","3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_BOTH_ENDS_20261227.md","a38def65abc165fadcb405e1a8c863c34fb801a439b94082c80be173be818f0c"],["cl_mainline_private_20261226\\cl_dg_1227\\both_ends_and_gate_check.py","be88757b8c472e608a9453d5ec7a13d64b2115e4b7f04d61a3b653d498ce355f"],["cl_mainline_private_20261226\\cl_dg_1227\\both_ends_and_gate_check.txt","b4f7472a1ee870fb51d3228f3b9d8fbd9ecc77de7f32de2c727d9ef97dd49d15"],["cl_mainline_private_20261226\\debt_r9_review_1227_01\\REVIEW_CHAIN_AND_FLOOR_20261227.md","e107c34faab1a41f6b411d26093857cedcd0923b0c71c7fb78916f5ccadcc213"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md","bce8b8ab218a8257831f777595833151caaa405fa667bd7c48ca9b94ccb452ce"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"],["cl_mainline_private_20261226\\debt_r9_review_1227_01\\records\\family_check.txt","90ce375bff23efaf150ab49f9746d1734d0f398e1d1ffdbb66c9fde1726991e0"],["cl_mainline_private_20261226\\debt_r9_review_1227_01\\trace.py","800a111fbc60eb1dbb77810bb692d8b5f126854cef8f80fd758ae9b904b7257b"],["cl_mainline_private_20261226\\debt_r9_review_1227_01\\records\\support.txt","0310662cb0506dc13c629c78c8d29c34a598b107d3713f5c5148ac10243c7e96"]]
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

