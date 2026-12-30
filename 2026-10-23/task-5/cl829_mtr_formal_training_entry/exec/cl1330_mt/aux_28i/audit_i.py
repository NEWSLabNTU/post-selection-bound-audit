"""Codex 28I. Scan actual expanded shell arguments and local added filenames."""
from pathlib import Path
import json,re,sys,ast
from hashlib import sha256
from start_i import root,base,eq,bind
def identity(label):
    eq(label,sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
identity("scanner before")
print("Source: calls_i.json, Codex from initial 28I shell input through capture 45. No other sessions.")
t=base/"records"
ops=json.loads("\n".join(bind(t/"calls_i.json","43c9a3d991d57e7b90ad41a4d49ab7e5705408e4280133af206bbe1291dc861a")))
eq("op count",len(ops),45)
refs={int(i):p for i,p in {"1":"cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_28I.md","2":"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_28I.txt","3":"cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28H_r2.md","4":"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28H_r2.txt","5":"cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html","6":"cl_mainline_coord_resume_20261226\\takeover\\records\\owner_aux_28i.json","7":"cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","8":"cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","9":"cl958_reviewer_tools_v6\\r3\\gate_all.py","10":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md","11":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt","12":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","13":"cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","14":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py","15":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py","16":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md","17":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\CLAIMS_HANDOFF_REMAINING_28.txt","18":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\speed27.py","19":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_VISIT_27.md","20":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_VISIT_27.txt","21":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\w21_sources_28h.tsv","22":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\a03_sources_28h.tsv","23":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md","24":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt","25":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\RELAY_AND_PATH_28.md","26":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_RELAY_AND_PATH_28.txt","27":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py","28":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\source_cg.py","29":"cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md","30":"cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt","31":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md","32":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt","33":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\W21_AM2_28.tsv","34":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py","35":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","36":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py","37":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\response_table\\read_mtr.py","38":"cl_mainline_coord_resume_20261226\\takeover\\records\\aux_mt_28.json","39":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\start_i.py","40":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\start_i.txt","41":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\rows_i.py","42":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\rows_i.txt","43":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\sources_i.py","44":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\sources_i.txt","45":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py","46":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\manual_i.py","47":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\check_i.py","48":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\doc_i.py","49":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\PLAN_PAIRING_28I.md","50":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_PLAN_PAIRING_28I.txt","51":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\check_i.txt","52":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\plan_gate_i.txt","53":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\first_evidence_i.py","54":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\first_evidence_i.txt","55":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\calls_i.json","56":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\first_exit_i.txt"}.items()}
eq("recorded first check (retained)",bind(t/"first_exit_i.txt","4522b6b76e4f139c170484bbc67ecb54f264f9fb6f5085ffa29e9edf0a3cf03d")[-1],"exit observed=1 expected=0")
for k in (45,46,47,49,50,51,53):
    p,h={"45":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py","573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"],"46":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\manual_i.py","33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb"],"47":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\check_i.py","e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa"],"49":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\PLAN_PAIRING_28I.md","99f57056ae617d63c7140ec667ae7a6784a3d2fa4a44f65b39973bd8e7da76c6"],"50":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_PLAN_PAIRING_28I.txt","f807f7c200acb3019d5f34fbd3c462a4603b6c1cbfc6ce69754779b2c950d751"],"51":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\check_i.txt","54ccc5cb551d3f983baca80b72b046592844fc8a3b168eba662020e81d3e6d89"],"53":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\first_evidence_i.py","2d154bd418550afd0ae8fa04a3236283ae75a234c448dea1de25323c0fa421fd"]}[str(k)]
    eq(p+" retained SHA",sha256((root/p).read_bytes()).hexdigest(),h)
traces={}
def see(p,stamp):
    path=str(p).replace("/",chr(92))
    traces.setdefault(path,set()).add(str(stamp))
risk=re.compile(r"(?:^|\n|[;|&])\s*(?:rm|del|move|rmdir|erase|ren|rd|mv|Remove-Item|Set-Content|Clear-Content|Move-Item|Rename-Item|Stop-Process|Start-Process|ssh|sftp|scp|rsync|sudo|kill|taskkill|sh|bash|curl|Invoke-WebRequest|git\s+(?:reset|push|clean))(?=\s|$)",re.I)
hits=[]
for no,op in enumerate(ops,1):
    s=op.get("cmd","")
    matched=risk.findall(s)
    for x in re.findall(r"'([^'\n]*)'",s):
        if x.startswith(("cl","C:"+chr(92))) and chr(92) in x:
            see(x,no)
    for file in op.get("add",[]):
        see(base.relative_to(root)/file,no)
    print("call",no,"kind",op.get("add",s.partition(" ")[0]),"risk observed=",matched,"expected=[]")
    hits+=matched
for i in range(1,57):
    see(refs[i],"C%02d"%i)
for d in ("research-core","research-analysis"):
    see(Path.home()/".codex/skills"/d/"SKILL.md","4,27")
m=base.parent
for folder in [m.parent/'cl1314_mt',m]+[m/name for name in ("response_table","first_read_fields","first_read_final","first_read_two_kept","order139s07","order139s08","tail08","terminal08","link08prod","first_read_pre06","first_read_pre06/site241")]:
    see(folder.relative_to(root),"26 names")
for p in ("audit_i.py","records/calls_i.json","records/first_exit_i.txt","records/audit_i.txt","records/premises_i.tsv"):
    see(base.relative_to(root)/p,"scan")
for k in (39,41,43,45,46,47,48,53):
    p=root/refs[k]
    nodes=ast.walk(ast.parse(p.read_text(encoding="utf-8-sig")))
    found=[(z.lineno,ast.unparse(z.func)) for z in nodes if isinstance(z,ast.Call) and isinstance(z.func,ast.Attribute) and z.func.attr in ("run","Popen","system","remove","unlink","rename","replace","kill","rmtree","send","connect","write_bytes","write_text")]
    print(p.name,"manual call-site review",found)
def role(k):
    if k in {1,2,3,4,5,6,7,8,10,11,40,42,44}:return "前提","0,1"
    if k in {16,17,19,20,21,22,23,24,25,26,27,29,30,31,32,33,35,36,37,38}:return "前提","1"
    if k in {12,13,14,15,34,45,46,47,49,50,51,52,54,56}:return "前提","2"
    if k==55:return "前提","3"
    if k in {18,28}:return "背景","既有软件定位"
    return "工具","核验或记录"
with (t/"premises_i.tsv").open("x",encoding="utf-8",newline="") as f:
    print("作用","陈述或用途","相对T5位置或本机技能","调用次序或脚本内绑定号",sep="\t",file=f)
    reverse={p:k for k,p in refs.items()}
    for path,ids in sorted(traces.items()):
        print(*role(reverse.get(path)),path,",".join(sorted(ids)),sep="\t",file=f)
print("Paths",len(traces),"operator review needed for inline filters, modules, gate children, and post-cutoff operations.")
print("No lookup outside this local operation record. Unmatched code and Python imports not recursively expanded.")
eq("destructive / remote shell hits",hits,[])
identity("scanner after")
