from pathlib import Path
from hashlib import sha256
import datetime,sys
P=Path(__file__).resolve().parent
print(datetime.datetime.now().astimezone().isoformat(),sys.version)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md","ca401504b7d6e5c74956f9f0c6c1560bfc0a0d1e23bcdcc2096b2cde73d2d7bb"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_GATES_AND_SOURCE_20261227.md","943411490c09dc6318dc39d4f2e75ab8fa5efaae68c3b375ddcbcbb1613530dc"],["cl_mainline_private_20261226\\cl_dg_1227\\split_and_certify_check.py","bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75"],["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md","130114aba0bf143a6da3e96c45cea22293b49af8b0803968f5d522f8f6ed7445"],["cl_mainline_private_20261226\\debt_r10_review_1227_01\\REVIEW_BOTH_ENDS_AND_GATES_20261227.md","7482d60adc8cf2600950db4f74da99948efdac9694729734e6514d63aa71f34b"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md","3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"],["cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl248_core.py","2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"],["cl_mainline_private_20261226\\cl_dg_1227\\debt_ledger_check.py","79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f"],["cl_mainline_private_20261226\\cl_dg_1227\\both_ends_and_gate_check.py","be88757b8c472e608a9453d5ec7a13d64b2115e4b7f04d61a3b653d498ce355f"],["cl_mainline_private_20261226\\debt_r10_review_1227_01\\trace.py","b4a26b48ba3d543430b2770e9814a1de2603d58b771af08b8805629fbc015383"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i in (0,1,3,4,5,6):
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


