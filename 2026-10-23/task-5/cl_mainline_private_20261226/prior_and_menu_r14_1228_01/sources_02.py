# My bare-name lookup matched the obsolete draft, not the specified version. See records/receipt_names.txt.
# Only change: for document 1 select the receipt #6 bound to the supplied SHA, no other input or criterion changed.
from pathlib import Path
from hashlib import sha256
import datetime,sys
s=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md","cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_THEORY_AND_R13_20261228.md","08688baca405c1e27f5251c3291c3538d4d461f7bd6bbac9c1a2cf8714d50a3e"],["cl_mainline_private_20261226\\fixed_weights_direction_1227_01\\FIXED_WEIGHTS_AND_DIRECTION_20261228.md","d6aa7bf7e4828a3a537aa754f6d1cd8e54e7d5dd6189c0f745c29525bce324a3"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_private_20261226\\fixed_weights_direction_1227_01\\CLAUDE_ANSWER.md","508eec3c146b80e021122916aece8e025477a6c7b154e1543c6571f0e0df3703"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_private_20261226\\mechanism_theory_r13_1227_01\\PRIOR.md","f384e973a6cf06141b55e32061ca2de7848c7e65721a184d1737fa2f2597699e"],["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md","e734485c4a8aeb5d330f6b0061edf3a13081b2cb0a0b09ec84fd713674b06b7c"],["cl_mainline_private_20261226\\fixed_weights_direction_1227_01\\trace14.py","0aab5e81b915ffc472792db4d8dc3fe316141f125ebf6921d37b7e3029c8fdb3"]]
print('local time',datetime.datetime.now().astimezone().isoformat(),sys.version)
for i,(f,h) in enumerate(s,1):
    p=Path(f)
    if i in (1,2,3):
        r=p.with_name('CLAIMS_'+p.stem+('_6.txt' if i==1 else '.txt'))
        print('receipt',r.name,'exists expected True actual',r.exists())
        assert r.is_file()
        lines=r.read_text('utf-8-sig').splitlines()
        print('receipt',r.name,'expected RESULT: PASS and bound hash, seen',lines[-1],h in ''.join(lines).lower(),sha256(r.read_bytes()).hexdigest())
        assert lines[-1]=='RESULT: PASS' and h in ''.join(lines).lower()
    actual=sha256(p.read_bytes()).hexdigest()
    print(i,p.name,'expected',h,'observed',actual)
    assert actual==h
print('RESULT: PASS')