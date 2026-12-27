from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\INVENTORY_SCOPE_FIRST.md","07e428256232530d2aacbf5aee0c3bf8de930e59959f0faa671df0a8bd10e251"],["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_S_CG_INVENTORY_20261227.md","98dcf825f9deacd3676d7bd53e26f97089332fe2ec4f1795c72a97ef74b2a079"],["cl_mainline_private_20261226\\astar_r5_review_1227_01\\SIGNED_BANDS_REVIEW_20261227.md","3b1c1acde5922fdf05f18a0a957874ea5942266918c1f38fa16703a32c6d7714"],["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md","cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\PLAN_SAME_SCOPE_27.md","8c00c529ec6eb2fd9717e1781468a22009b1e125557c402ce817d2f8b623bbfc"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\FIRST_PAIR_HANDOFF_27.md","c23c807576b00887d3a153a5445e0ea2d8952fc633b13050cc4e83f26310335e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md","be7d895417dd7d02b0892786917e2ba3c7a29eea5ee5a6ae685d20c9d193bb58"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_private_20261226\\astar_r5_review_1227_01\\direct_loss.py","2c662013465f6c5cbd434400b72c0a46af3c0af0830bea1b46c29d17e05ee42b"],["cl_mainline_private_20261226\\astar_r5_review_1227_01\\records\\direct_loss.txt","9b21a592108190ce1bd7432e4c9ef948a44b68dc9107d0812952eba3ab57234d"],["cl_mainline_private_20261226\\astar_r5_review_1227_01\\two_bands.py","892a51d726afccabbb5861967c8462424111eb43a8a9873440e97e3c321480e1"],["cl_mainline_private_20261226\\astar_r5_review_1227_01\\records\\two_bands.txt","7c602a4360383ebd4b3f2f42278fa5527e9efb6ebd934cdc2f3217cf6bc81fdb"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i<8:
        matches=[]
        for j in range(1,11):
            r=p.with_name('CLAIMS_'+p.stem+('' if j==1 else '_'+str(j))+'.txt')
            if r.is_file():
                h=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+ref in h:matches.append((r,h[-1]))
        print(i,'expected paired matching RESULT: PASS, actual',matches)
        assert matches and matches[-1][1]=='RESULT: PASS'
        print(i,'receipt hash',digest(matches[-1][0]))
    print(i,p,'actual',digest(p),'expected',ref,len(p.read_text(encoding='utf-8-sig').splitlines()));assert digest(p)==ref
for p,ref in [(Path('cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),(Path('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'),'32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')]:
    print('tool',p,'actual',digest(p),'expected',ref);assert digest(p)==ref
for k in ('research-core','research-analysis'):
    print('skill',k,digest(Path.home()/'.codex'/'skills'/k/'SKILL.md'))
print('RESULT: PASS')