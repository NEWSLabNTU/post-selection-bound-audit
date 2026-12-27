from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r4_THREE_TABLES.md","78131bfea2ec9c8dadffa3b576d0d358bb760873161031899e31a352e1c2e8e7"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_STRONG_COMPARATOR_20261227.md","59917b8f21d9b1936c01526cde80b26528e5e1e04dcfd218bf8b20e12c4b8dab"],["cl_mainline_owner_20261227\\OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r3_THREE_TABLES.md","c5340210acb8235f057908b45fa0e478e6ac106575b625255a9463c1ca03db60"],["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_consult_deepen_20261225\\LEDGER_SNAPSHOT_20261225.txt","d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\b2_1226\\null_core.py","0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"],["cl_mainline_private_20261226\\dg_r3_review_1227_01\\records\\slope_scope.txt","30ed48b7bf6be972a96985e409d8cbbd63d0238239b6a9ded4894fbfb3830e66"]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i in [0,1,3,5]:
        found=[]
        for r in [p.with_name('CLAIMS_'+p.stem+a+'.txt') for a in ['']+['_'+str(j) for j in range(2,11)]]:
            if r.is_file():
                txt=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+ref in txt: found.append((r,txt[-1]))
        print('expect paired receipt RESULT: PASS',found)
        assert found and found[-1][1]=='RESULT: PASS'
        r=found[-1][0]
        print('receipt',r,sha256(r.read_bytes()).hexdigest())
    data=p.read_bytes()
    h=sha256(data).hexdigest()
    print('file',p,'observed',h,'expected',ref,len(data.decode('utf-8-sig').splitlines()));assert h==ref
for sk in ['research-core','research-analysis']:
    p=Path.home()/'.codex'/'skills'/sk/'SKILL.md'
    print('skill used',sk,sha256(p.read_bytes()).hexdigest())
s=Path('cl958_reviewer_tools_v6/r3/gate_all.py')
h=sha256(s.read_bytes()).hexdigest()
ref='9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'
print('gate',h,'expected',ref); assert h==ref
print('RESULT: PASS')