from pathlib import Path
import hashlib
p=Path(__file__).resolve().parent
root=p.parents[2]
refs=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_ICML_AUDIT_S45_20261228.md","22e254c621e1d859548594531954c477006b362ddae7e1aa5cafa9b0b4bc1d24"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_01\\ICML_AUDIT_AND_NOVELTY_S45_r2.md","f3bc7cc123084832dfc678bb786f4cb484c2aaf55b3af7c05b8144cd863a0931"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"]]
def check(key,a,b):
    print(key,'observed',a,'expected',b)
    if a!=b: raise ValueError(key)
c=root/"cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_ICML_AUDIT_S45_20261228_2.txt"
t=c.read_text('utf-8-sig').splitlines()
check(c.name,t[-1],'RESULT: PASS')
check('receipt filled digest', t[1].split()[-1],refs[0][1])
print('receipt binding',hashlib.sha256(c.read_bytes()).hexdigest())
for r,sha in refs: check(r,hashlib.sha256((root/r).read_bytes()).hexdigest(),sha)
print('RESULT: PASS')