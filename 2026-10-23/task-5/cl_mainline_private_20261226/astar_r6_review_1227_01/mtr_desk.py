from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\inventory27.py","eacd605c7e4dfee3805a9ffcc3c2c13bc85957ae3d67c99e901ebad2cbacaaa3"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\first27.py","120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\records\\check_first27.py","435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\records\\check_first27.txt","e73880a18b8ba046b943b6f22b39b968bfa93e2abb6a60d206e0b40c8c6277b6"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py","93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\scope27.py","fd3114f03aa9158fe3db2d1d61f3c2acfc1b18f4bf79b32bc5b2fd216475509c"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\items18_k31.py","45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    print(i,p,'actual',digest(p),'expected',ref,len(p.read_text(encoding='utf-8-sig').splitlines()));assert digest(p)==ref
for p,ref in [(Path('cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),(Path('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'),'32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')]:
    print('tool',p,'actual',digest(p),'expected',ref);assert digest(p)==ref
for k in ('research-core','research-analysis'):
    print('skill',k,digest(Path.home()/'.codex'/'skills'/k/'SKILL.md'))
print('RESULT: PASS')
for j,interval in [(0,[87,106,107]),(1,[81,86,94,96,103,108,114,129]),(2,[93,97,105]),(3,[28,29,30,31,32]),(4,[*range(509,545)]),(5,[602]),(6,[62,131,144]),(8,[27,40,83])]:
    for k in interval:print(j,k,Path(files[j][0]).read_text(encoding='utf-8-sig').splitlines()[k-1])
for j in [1,4,7]:
    for k,l in enumerate(Path(files[j][0]).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(key in l for key in ['unchanged','on_zero','acted_zero','on_same','equal_same','same_count','zero_gain','zero_change','def complete','onbase','acted_equal','zero_act','CG|F0','zero_n','same_base','on_equal']):
            print(j,k,l)
