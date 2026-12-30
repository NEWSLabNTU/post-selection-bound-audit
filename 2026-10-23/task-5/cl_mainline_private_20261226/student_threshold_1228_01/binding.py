from pathlib import Path
import hashlib
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
L=[["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt","6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt","67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt","e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],["cl_mainline_private_20261226\\r16_sign_review_1228_01\\CLAIMS_REVIEW_SIGNING_PAGE_20261228.txt",None],["cl_mainline_private_20261226\\r16_sign_review_1228_01\\REVIEW_SIGNING_PAGE_20261228.md","ebedd0da069559048f4e125929252f3979b2fcde67c201592f6e77c4c1109713"]]
for i in (0,2,4,11):
    p,h=L[i];f=Path(p)
    print('receipt',f,'exists',f.is_file(),'expected True')
    assert f.is_file()
    s=f.read_text(encoding='utf-8-sig')
    print('last',s.splitlines()[-1],'expected RESULT: PASS','digest included',L[i+1][1] in s,'expected True')
    assert s.splitlines()[-1]=='RESULT: PASS' and L[i+1][1] in s
for p,h in L:
    obs=sha(Path(p))
    print('expected',h or 'previous receipt, no digest supplied')
    print('bind',p,obs)
    if h is not None:assert h==obs
for n in ('research-core','research-analysis'):
    p=Path(r'C:\Users\12254\.codex\skills')/n/'SKILL.md'
    print('skill',n,sha(p))
print('RESULT: PASS')