"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1554":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1555":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1558":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],"1564":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_VISIT_27.md","80249ba40e33c0d28bd8d1f8a561e52a1dc0210e0d854aa3ad78cf3a409098ed"],"1565":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_VISIT_27.txt","4823b373d4c578132ade820eff09327bd521dfe14fd026b5dd692165ff634aee"],"1566":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.txt","5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17"],"1569":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_verify_demo.txt","c87134e3c96a6e8f64e3f4bcd91e62b84f05ecacae53f549372770bd2111c795"],"1571":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\index_visit.txt","31adccdd6f1975913c7ce2ab600994e0dab46760dbd3c2629a6c0a8b6be51404"],"1572":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\standin_files.tsv","8a8a1f2d879983941152a8c05b27c8743e43100637b6a6c90e1e4d3a95177ad9"],"1573":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_visit_final.py","8a9187a99e272227e22b24e922f3ee0f05db541faf20b16fe5c6bc0a2ec59e77"],"1574":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_visit_final.txt","9e4fd4923ec447580acc545e2384d8325a0c2394c9df1d90155d025b0785f164"],"1575":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\premises_visit_final.tsv","f00ecd1d3a5a55d358ae756ecbf39c1abef62dbcd4f131eebb36d5a97e65a175"],"1576":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\calls_visit_final.tsv","dd9a414f53677161b6b7366b24f7dec90c0fe9c1eee945dbf9df19995364fedf"],"1577":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_VISIT_27.md","7bb4ce34203741b0f180aa836a7adfc56a343f1a999f4c6d91a9872869764cac"],"1578":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_VISIT_27.txt","9feed2db8cdc0d01aace8649096cf7de607239c886cef9e204f9fb7c80d5f5c1"],"1579":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper_HANDOFF_VISIT_27.txt","f0fff63191e85c06422ad41cc5984090997497d46d16b52bcfbae130d7746253"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
src={}
for k,(f,h) in pins.items():
    v=Path(f).read_bytes()
    check(k,sha(v),h)
    src[int(k)]=v.decode('utf-8-sig')
def chk_claims(n,N):
    ls=src[n+1].strip().splitlines()
    check('receipt:'+str(n),ls[1].split()[-1],pins[str(n)][1])
    check('result:'+str(n),ls[-2:],['flags: 0','RESULT: PASS'])
    lines=[r.split(' | ') for r in src[n].splitlines() if r.startswith('C') and (' | sha | ' in r or ' | exec | ' in r)]
    check('refs:'+str(n),len(lines),N)
    for k,kind,path,val in lines:
        if not(path.startswith('T5\\') and '..' not in Path(path[3:]).parts):raise ValueError(k)
        check(k,sha(Path(path[3:]).read_bytes()),val)
check('scan',src[1574].count('\nMATCH '),9)
check('index',len(src[1572].strip().splitlines())-1,129)
check('plan demonstration',src[1566].strip().splitlines()[-1],'RESULT: PASS')
check('prior review',src[1569].strip().splitlines()[-1],'RESULT: PASS')
chk_claims(1577,83)
for x in (1554,1555,1558,1564,1565,1566):
    check(str(x)+' linked',pins[str(x)][1] in src[1577],True)
check("after",own(),sys.argv[1])
print("RESULT: PASS")
