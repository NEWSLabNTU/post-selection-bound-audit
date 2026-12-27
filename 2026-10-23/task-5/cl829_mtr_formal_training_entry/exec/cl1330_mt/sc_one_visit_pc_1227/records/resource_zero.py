from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
import traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
refs={"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1600":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64"],"1601":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"],"1603":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\zero_visit.txt","19985474433b634cdcfa86125770d97bc92224238db488bbce4406b2e086e4a1"],"1605":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\visit_sources.txt","823f7cb74a53203a7d6f75c089018a6a0406e870e644e815a9b6d186104e9e0d"],"1607":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\authority_visit.txt","b7648e929e91d1232a427b572d8f8c786a64e4488a37d8358fbac0d03c1cee51"],"1619":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_visit.txt","452fb858a9fffaf444fdaaf9c9d0899b7bf53a9398e13a209d5e3d1eb5022f4a"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1625":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\paper.py","bec0d1375454ece2406906e94daefde91153fdca16e906d7939e785b40551d07"],"1638":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"],"1640":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\assemble_visit.txt","11621bc8911b708d88f33a1b44f7e160eb851ebbf63a979d320d899d4d0240fd"],"1641":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1642":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1643":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],"1644":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"],"1645":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.py","c4a68f297a476e5734dd188180796d56e76b279e0f0c0a4c51f7ff63f5f8510a"],"1646":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_VISIT_27.md","80249ba40e33c0d28bd8d1f8a561e52a1dc0210e0d854aa3ad78cf3a409098ed"],"1647":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_VISIT_27.txt","4823b373d4c578132ade820eff09327bd521dfe14fd026b5dd692165ff634aee"],"1649":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.txt","5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17"],"1664":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_VISIT_27.md","7bb4ce34203741b0f180aa836a7adfc56a343f1a999f4c6d91a9872869764cac"],"1665":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_VISIT_27.txt","9feed2db8cdc0d01aace8649096cf7de607239c886cef9e204f9fb7c80d5f5c1"]}
def read(k):
    file,h=refs[str(k)]
    p=root/file
    ck('exists '+str(k),p.is_file(),True)
    b=p.read_bytes()
    ck('sha '+str(k),sha(b),h)
    return b

for a,b in [(1601,1600),(1665,1664)]:
    claim=read(a).decode('utf-8-sig').splitlines()
    ck('last '+str(a),claim[-1],'RESULT: PASS')
    d=refs[str(b)][1]
    ck('bound '+str(b),any(d in line.lower() for line in claim),True)
    body=read(b)
    say('claim binding',[line for line in claim if d in line.lower()])
for k in refs:
    if k not in ('1601','1600','1665','1664'):read(k)
rel=json.loads((root/refs['1513'][0]).read_bytes())
say('release interpreter',rel['interpreter'])
ck('release interpreter sha256 field',bool(re.fullmatch('[a-f0-9]{64}',rel['interpreter']['sha256'])),True)
ck('prior PASS',(home/'records/check_visit.txt').read_text(encoding='utf8').splitlines()[-1],'RESULT: PASS')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
