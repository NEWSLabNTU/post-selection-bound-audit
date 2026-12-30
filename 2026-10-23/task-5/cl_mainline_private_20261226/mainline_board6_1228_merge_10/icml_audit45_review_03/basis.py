from pathlib import Path
from hashlib import sha256
root=Path(__file__).resolve().parent.parents[2]
def check(name,a,b):
    print(name,'observed',a,'expected',b)
    if a!=b:raise ValueError(name)
c=root/"cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_FOUR_TERM_SPLIT_20261228_2.txt"
t=c.read_text('utf-8-sig').splitlines()
refs=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_FOUR_TERM_SPLIT_20261228.md","634fbd30da3e8d238433f05f307fb7f4706b8f9a84c30aa133d5431329505403"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_02\\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md","9931fbabbc856534caa337156d52ebda16d49471eaa663842e28117581f9c35f"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_operations_20261222\\CALIBRATION_COSINE_REVIEW_20261222_r2.md","96a9d6190e283a2c40f25754f7b4f13901cf8ef7312abff088cdb0ca49ddc633"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"]]
check(c.name,t[-1],'RESULT: PASS')
check('receipt',t[1].split()[-1],refs[0][1])
print('receipt sha',sha256(c.read_bytes()).hexdigest())
docs={}
for r,h in refs:
    by=(root/r).read_bytes()
    check(r,sha256(by).hexdigest(),h)
    docs[r]=['']+by.decode('utf-8-sig').splitlines()
for line in docs[refs[0][0]]:
    if ' | line | ' in line:
        id,kind,name,loc,term=line.split(' | ')
        check((id,loc,term),term.split('"')[1] in docs[name[3:]][int(loc)], True)
print('RESULT: PASS')