from pathlib import Path
from hashlib import sha256
from ast import literal_eval
root=Path(__file__).resolve().parent.parents[2]
def check(name,a,b):
    print(name,'observed',a,'expected',b)
    if a!=b:raise ValueError(name)
c=root/"cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_STRENGTHEN_CEILING_20261228.txt"
t=c.read_text('utf-8-sig').splitlines()
refs=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_STRENGTHEN_CEILING_20261228.md","b44cffb499a44b3a25ef6d57739499a2590fad9d3f39f41949ee216db236a603"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_03\\FOUR_TERM_HINDSIGHT_S45.md","f6b053e7249298d6050e1f38e9b974b3ffbc2dff8bae7ddbc94fca8320754e9e"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"]]
check(c.name,t[-1],'RESULT: PASS')
check('receipt',t[1].split()[-1],refs[0][1])
print('receipt sha',sha256(c.read_bytes()).hexdigest())
docs={}
def take(r):
    by=(root/r).read_bytes()
    docs[r]=['']+by.decode('utf-8-sig').splitlines()
    return sha256(by).hexdigest()
for r,h in refs:check(r,take(r),h)
for line in docs[refs[0][0]]:
    if ' | line | ' in line:
        id,kind,name,loc,term=line.split(' | ')
        r=name[3:]
        if r not in docs:
            if r not in (r'cl1329_keyan11\da29\e2e_02\fit29\k6_cells.py',r'cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md'):raise ValueError(name)
            print('bind',r,take(r))
        check((id,loc,term),literal_eval(term[len('contains '):]) in docs[r][int(loc)],True)
print('RESULT: PASS')