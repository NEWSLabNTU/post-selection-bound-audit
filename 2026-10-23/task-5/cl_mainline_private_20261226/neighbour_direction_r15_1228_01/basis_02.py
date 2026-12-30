from pathlib import Path
from hashlib import sha256
import json
root=Path.cwd()
named=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md","8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md","98f1bad475abbef4218d4bd5934349c38732fb33e249796faa58ae20402d37f7"],["cl_mainline_private_20261226\\conditional_mean_oof_1228_01\\OOF_MEAN_BOUND_20261228.md","7fc73cff786a323190065c05bc817d6790c1e3c02ab894b0109537c284e612cf"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md","cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],["cl_mainline_private_20261226\\conditional_mean_oof_1228_01\\worlds.py","a5ba083d34a5ab65455e474634a5689b78cf86bc10c830dfa732d3f10652f0ab"],["cl_mainline_private_20261226\\conditional_mean_oof_1228_01\\records\\worlds.txt","2577825451feafd5941600efc81b546a22e59b7bfc8d85b52419383de8b7275f"],["cl_mainline_private_20261226\\conditional_mean_oof_1228_01\\consult_checks.py","912883469fb858134c445a32e3e92d3f8c64fcec23cbe14d154597c79cde17ae"],["cl_mainline_private_20261226\\conditional_mean_oof_1228_01\\records\\consult_checks.txt","9b8a6633476b9612bcd42963c32c4d5c0350a661baf543deb0a7a2620fb3ad42"],["cl_mainline_private_20261226\\prior_and_menu_r14_1228_01\\PRIOR_AND_MENU_20261228.md","8c826fd93ad082d75c32e20207a2c8131bc3db6ef9862646b9b1cd8469b6327a"]]
for i,(name,h) in enumerate(named,1):
    f=root/name
    if i<=3:
        receipt=f.with_name("CLAIMS_"+f.stem+("_2.txt" if i==1 else ".txt"))
        print('receipt',receipt.name,'present observed',receipt.is_file(),'expected True')
        if receipt.is_file():
            lines=receipt.read_text(encoding="utf-8-sig").splitlines()
            print('receipt sha',sha256(receipt.read_bytes()).hexdigest(),'expected signed target',h,'observed contained',any(h in ln.lower() for ln in lines),'expected RESULT: PASS observed',lines[-1])
            assert any(h in ln.lower() for ln in lines) and lines[-1].strip()=='RESULT: PASS'
        else: raise SystemExit(2)
    actual=sha256(f.read_bytes()).hexdigest()
    print(i,f.name,'observed',actual,'expected',h)
    assert h==actual
print('RESULT: PASS')