from pathlib import Path
import sys,hashlib
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print(sys.version)
files=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_STUDENT_BAR_20261228.md","19dfd9ce2dfa4d0fb017eb94ba75cab16a440e72aa8f5d356eef1fac8ac850b4"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],["cl_mainline_private_20261226\\student_threshold_1228_01\\STUDENT_RECOVERY_REVIEW_20261228.md","a662dc8d0d24bde79b89448f61153ab4cdfc650224a6bc98c5c1084118325b3d"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"]]
for i,(n,h) in enumerate(files):
    f=Path(n)
    if i in (0,2,3,5,6):
        cs=sorted(f.parent.glob('CLAIMS_'+f.stem+'*.txt')) if i==0 else [f.parent/('CLAIMS_'+f.stem+('_2' if i in (2,3) else '')+'.txt')]
        valid=[]
        for q in cs:
            if q.is_file():
                r=q.read_text(encoding='utf8').splitlines()
                if r and r[-1]=='RESULT: PASS' and any(h in k for k in r):valid.append(q)
        print('matching receipt, digest and RESULT: PASS',n,'expected >=1 observed',len(valid))
        assert valid
        print('receipt',valid[-1],digest(valid[-1]))
    obs=digest(f)
    print('expected',h)
    print('bind',n,obs)
    assert obs==h
for label in ('research-core','research-analysis'):
    print('skill',label,digest(Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'))
print('RESULT: PASS')