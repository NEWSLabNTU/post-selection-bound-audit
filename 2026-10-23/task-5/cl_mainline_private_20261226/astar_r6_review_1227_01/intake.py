from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md","3432be24b105a5978a1fee8a650a88ae20d61d1fd2c8fbcb063a882f78af276f"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_CROSSFIT_20261227.md","91e178ef6399375dfb4194336762b5712f9e2f591080a2c53617cdf7bd595240"],["cl_mainline_private_20261226\\cl_dg_1227\\give_way_check.py","601df4c87961c4f76adfbc624ccd33e1694716e5d219b4cfccd2c2de17d0f6b1"],["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md","26e837440a751b85ff98711fb589431451b3923f36dab0d5f4cc4611092b2115"],["cl_mainline_private_20261226\\astar_cf_review_1227_01\\CROSSFIT_AND_COMPARATOR_20261227.md","e6512f7c3be54e577d07f2d1fe76ea1db4a99492e70cc6a0bc1913b77c230b2b"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md","be7d895417dd7d02b0892786917e2ba3c7a29eea5ee5a6ae685d20c9d193bb58"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md","cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\FIRST_PAIR_HANDOFF_27.md","c23c807576b00887d3a153a5445e0ea2d8952fc633b13050cc4e83f26310335e"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i<9 and i!=2:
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