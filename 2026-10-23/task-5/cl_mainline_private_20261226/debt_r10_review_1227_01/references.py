from pathlib import Path
from hashlib import sha256
import datetime,sys
P=Path(__file__).resolve().parent
print(datetime.datetime.now().astimezone().isoformat(),sys.version)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_private_20261226\\cl_dg_1227\\debt_ledger_check.py","79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f"],["cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl248_core.py",None],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md","beaa5ec03db9c55361724e53c7e043ec0d54a51ef938d297db7a41801e3877ba"],["cl_mainline_private_20261226\\debt_r9_review_1227_01\\records\\pressures.txt","a9fb5ac1dc60c53184fb28053eabd6027e4d489f752c7e228b1bf17bfeb008d5"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i==1:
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


