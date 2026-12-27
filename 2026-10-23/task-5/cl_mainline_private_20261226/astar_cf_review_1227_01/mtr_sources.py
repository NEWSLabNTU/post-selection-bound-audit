from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\inventory27.py","eacd605c7e4dfee3805a9ffcc3c2c13bc85957ae3d67c99e901ebad2cbacaaa3"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\first27.py","120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\records\\check_first27.py","435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\records\\check_first27.txt","e73880a18b8ba046b943b6f22b39b968bfa93e2abb6a60d206e0b40c8c6277b6"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\receive27.py","fbbadd11f7cd22340f45d01b0cacb187df8bfceb5f7af2fa93ad24ff942d0dd3"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py","0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_sink40.py","711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fields31.py","9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\joint.py","88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SAME_SCOPE_R2_20261227.json","3b252be85ec5586deb168b917a0b594f9636814b3745eccb8209a0cf7030459d"],["cl_mainline_coord_resume_20261226\\takeover\\OWNER_S_CG_PRIORITY_20261227.json","396d5f8bdcb0f6e7e1f47c715950efb5a885a8e147c152dd25875f31ff6932fa"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md","cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c"],["cl_mainline_coord_resume_20261226\\takeover\\START_INVENTORY_S_CG_20261227.md","966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa"],["cl_mainline_coord_resume_20261226\\takeover\\INVENTORY_S_CG_FIRST_DESK_20261227.md","020e9e1a0ce3ab63333e15721e7268a18ed40e232324f068859c38e7bbf3b7ee"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i>=17:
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