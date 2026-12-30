"""Initial binding. Only enumerates exact dispatch receipt candidates."""
from pathlib import Path
from hashlib import sha256
def sha(p):return sha256(p.read_bytes()).hexdigest()
for name,h in [["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_R16_REVIEW_20261228.md","9af1c44bdd1af84865f470964bb14d7b5af6a1948136c5f6e3f5264f7ec281e2"],["cl_mainline_private_20261226\\r16_review_1228_01\\REVIEW_R16_20261228.md","a75a68edb422ad6e56ca592d7abf08b2792c9420856135949f669a4ef1442a53"]]:
    f=Path(name)
    cs=sorted(f.parent.glob('CLAIMS_'+f.stem+'*.txt'))
    valid=[]
    for q in cs:
        raw=q.read_text(encoding='utf-8-sig')
        if h in raw and raw.splitlines()[-1]=='RESULT: PASS':
            valid.append(q)
    print('receipts',len(cs),'matches',len(valid),'expected at least one',f.name)
    assert valid
    chosen=valid[-1]
    print('bind',chosen,sha(chosen))
    print('observed',sha(f),'expected',h,'last RESULT: PASS')
    assert h==sha(f)
    print('bind',f,h)
for name,h in [["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md","8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],["cl_mainline_private_20261226\\cl_dg_1227\\prior_share.py","8aeea4cbc2e547be0352558ef03d806376a212edbcb1ce05a09b130c5cadb866"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl253_core.py","b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl240_core.py","bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e"],["cl_mainline_private_20261226\\r16_review_1228_01\\records\\review_axis_r2.txt","b618659e5133c4469e7fef5d632cbc01eac7ce4c70733ea79c0ee8bf9accbffb"],["cl_mainline_private_20261226\\r16_review_1228_01\\mc_direction.py","11e611260f58456cd69c835b6197fbd84eb3b4205390f8dbafc485ecce6c9a33"],["cl_mainline_private_20261226\\r16_review_1228_01\\records\\mc_direction.txt","a168308c25dd68dd39f79a9fc5f255e3efdd6baa593c76a130dca327dd94d09a"]]:
    f=Path(name)
    print('expected',h)
    print('bind',f,sha(f))
    assert sha(f)==h
print('RESULT: PASS')