import hashlib,sys,datetime,os
import importlib.util
from pathlib import Path
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
print('start', datetime.datetime.now().astimezone().isoformat(),sys.version)
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md","e734485c4a8aeb5d330f6b0061edf3a13081b2cb0a0b09ec84fd713674b06b7c"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_CERTIFICATE_AND_MENU_20261227.md","97c25bcd55cebded77b7157575e00ed74b6b245c0f3d397d703f0f1b378917d7"],["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],["cl_mainline_private_20261226\\joint_certificate_1227_01\\CERTIFICATE_AND_MENU_20261227.md","49357343353dbd1f3386df5bc966b142fc15d54b4b26eb7c21c0880446ddb06c"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_private_20261226\\debt_r10_review_1227_01\\REVIEW_BOTH_ENDS_AND_GATES_20261227.md","7482d60adc8cf2600950db4f74da99948efdac9694729734e6514d63aa71f34b"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md","4b527fccf7bb70af97c72f5841fd137143b4d2daaadd9724878dc60a73992a03"],["cl_mainline_private_20261226\\debt_r11_review_1227_01\\trace.py","a41a19dc1bd35a1937a348cfca21f1c45e13767d59b9067c3d2c0855e9206f4a"],["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl_mainline_private_20261226\\joint_certificate_1227_01\\PRIOR.md","857aad63f61e4880de59fbe1eef4b2ab527d9748635fc2aee10cca5063ba1a1a"],["cl_mainline_private_20261226\\joint_certificate_1227_01\\QUESTION.md","cac431efaed44f6b1e3cf0fc3211420047c13dc9164a7260817cda94c21c89fe"],["cl_mainline_private_20261226\\joint_certificate_1227_01\\ask_once.py","96d1f8f6624592536e92024a0f3d3562a6eb9d1c1fb13d6332d58260463ae1f6"],["cl_mainline_private_20261226\\joint_certificate_1227_01\\claude_retry.py","2c3ff84fbd8462287070e2e18783b30e986af58ddeb6b6ea787100c9e243c1ca"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"]]
for i,(f,s) in enumerate(files,1):
    p=Path(f)
    if i in (1,2,3,4):
        matches=[]
        for suf in ['',*['_'+str(j) for j in range(2,14)]]:
            r=p.with_name('CLAIMS_'+p.stem+suf+'.txt')
            if r.is_file():
                lines=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+s in lines:matches.append((str(r),lines[-1],digest(r)))
        print(i,'expected matching RESULT: PASS, observed',matches)
        assert any(v=='RESULT: PASS' for _,v,_ in matches)
    print(i,'expected',s,'actual',digest(f),p.name)
    assert digest(f)==s
print('RESULT: PASS')
