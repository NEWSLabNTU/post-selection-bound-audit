from pathlib import Path
from hashlib import sha256
import sys,platform,importlib.util
P=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md","8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2"],["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES_2.txt","4c7e1d72daff8d21b59ed6bf93d679e7b69ed6ee34f310c61de8df39c5ee9c5e"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md","98f1bad475abbef4218d4bd5934349c38732fb33e249796faa58ae20402d37f7"],["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.txt","48177daa1657c9d4c67af142ce1a302d656f8f8da108bb6c1f9760f3fbf75d4d"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"],["cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\directions.py","526908ca83075c82a1e73491b56fc9cde53777527d3cb39b3989a696752ff321"],["cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\directions.txt","ab23ec45bcc98655e7a7479773c83ec7c736c916f089208fc2e06bf1c52265ea"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],["cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\DIRECTION_R15_REVIEW_20261228.md","c4e58e731c311355de94380dedf2e1b73acedabbab75e2e88b121335d7c52853"]]
print('local scientific audit; no real rows',sys.version,platform.machine(),platform.processor())
def digest(p):return sha256(Path(p).read_bytes()).hexdigest()
for i,j in [(0,1),(2,3),(16,None)]:
    f,h=P[i]
    p=Path(P[j][0]) if j is not None else Path(f).with_name('CLAIMS_'+Path(f).stem+'.txt')
    s=p.read_text(encoding='utf-8-sig').strip().splitlines()
    print('CHECK receipt',p,digest(p),'expected',P[j][1] if j else 'report SHA contained; final RESULT: PASS', s[-1],h in '\n'.join(s))
    assert (j is None or digest(p)==P[j][1]) and s[-1]=='RESULT: PASS' and h in '\n'.join(s)
for i,(p,h) in enumerate(P,1):
    a=digest(p)
    print('Input',i,p,'observed',a,'expected',h)
    assert a==h
for n in ['numpy','scipy','numba','sympy','gmpy2']:
    print(n,importlib.util.find_spec(n) is not None)
print('RESULT: PASS')
