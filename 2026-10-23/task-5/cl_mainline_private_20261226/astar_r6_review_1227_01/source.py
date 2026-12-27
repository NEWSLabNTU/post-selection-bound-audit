from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\HANDOFF_SAME_SCOPE_R2_PC_27.md","34e3c0aeb6d2e068e4bcbf93ca892369494f7d4ef26c77a9e09a43cf1037fe2b"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md","cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c"],["cl_mainline_coord_resume_20261226\\takeover\\START_INVENTORY_S_CG_20261227.md","966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa"],["cl_mainline_private_20261226\\astar_cf_review_1227_01\\crossfit.py","55209eed83871ef6774375243688c58944826b2ad389d60a1b674c1886ea81e2"],["cl_mainline_private_20261226\\astar_cf_review_1227_01\\trace.py","90f109eac6268c8fb86b2f9cc69b682c00a86c9eb2aa973813384d9e9e0e58c3"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i<3:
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