from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md","97e2e39c26b6b80ad715c6141da6d88428b7831f2b3c529a5eb7096270a7cc16"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_GIVE_WAY_20261227.md","b7cc3d1168f9253e9f69db4afc454ebc601aab4f18a0d1a1222bfc9ba1de8235"],["cl_mainline_private_20261226\\cl_dg_1227\\split_slope_check.py","33385e14fe23f1eda3367eb54f8ac64b2743f6e76a92f054b4f4edafa21505be"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\REVIEW_GIVE_WAY_20261227.md","ed2249c43432dfdbf09928c1a1ba5a4e715ca7d400c13373a3b644fe16326dbd"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md","3432be24b105a5978a1fee8a650a88ae20d61d1fd2c8fbcb063a882f78af276f"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\nested.py","5e8729d39683f1b3217299e8327a213f59e6942996967dc74a7ebbe2bf74594d"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\records\\nested.txt","3c172f58b67c9cafd81a424540c51fe727bbd0d92b3629e23de182456f30eef1"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\stable.py","a49e77ac956a873e5dca91d7e75161051110086a62feeb2b7b49d2c1fb867fe9"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\records\\stable.txt","5781a7b507282cbee92c94bc82074a0bc251f6a0f6452f3977dcf8190822bbb2"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\profile.py","fd1e7c1fe75388d43f6cfce43271e22acf8bfdb914a4127febb6198e4ea4e851"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\records\\profile.txt","d4ec8136fc0c2abecc656123aa185338931f4fc1173e32d1428c85dfd0cbc3e2"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\records\\controls.txt","844572de96f5a4344021826fa1344e23a5d4fb2bdd4f3ac34096f64459143449"],["cl_mainline_private_20261226\\astar_r6_review_1227_01\\trace.py","65c1dd76bc173d955ba6f56e42516448db4732230cd51259eb722e7a09475407"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i<6 and i!=2:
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