"""Codex 28I supplemental operation log, expanded shell commands plus file additions."""
from pathlib import Path
from intake_r import base,root,eq,bound
import ast,sys,re,json
bound(Path(__file__),sys.argv[1])
out=base/"records"
ops=json.loads(bound(out/"calls_r.json","5af53a262869cdb26f9dd5e10850e2045cd388661231f641998b397bb80e84a7"))
tails=json.loads(bound(out/"returns_r.json","8f1b82dab3977eb8125d77ed7e059927e60c9fa9758bf6d7e477a5b0061007a4"))
items={int(k):v for k,v in {
 "1": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_28I.md",
 "2": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_28I.txt",
 "7": "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
 "8": "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
 "9": "cl958_reviewer_tools_v6\\r3\\gate_all.py",
 "12": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py",
 "13": "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
 "14": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py",
 "15": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py",
 "34": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py",
 "40": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\start_i.txt",
 "45": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py",
 "46": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\manual_i.py",
 "47": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\check_i.py",
 "48": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\doc_i.py",
 "49": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\PLAN_PAIRING_28I.md",
 "50": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_PLAN_PAIRING_28I.txt",
 "51": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\check_i.txt",
 "53": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\first_evidence_i.py",
 "54": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\first_evidence_i.txt",
 "55": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\calls_i.json",
 "56": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\first_exit_i.txt",
 "57": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\audit_i.py",
 "58": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\audit_i.txt",
 "59": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\premises_i.tsv",
 "60": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md",
 "61": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PAIRING_AND_KEY_28I_R2.md",
 "62": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt",
 "63": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\intake_r.py",
 "64": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_STOP_MTR_WOMD_28I.txt",
 "65": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\sample_r.py",
 "66": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\scalar_r.py",
 "67": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\intake_r.txt",
 "68": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\legacy_r.py",
 "69": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\make_book_r.py",
 "70": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\proof_r.py",
 "71": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\legacy_r.txt",
 "72": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\TABLE_PROTOCOL_R.md",
 "73": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\CLAIMS_TABLE_PROTOCOL_R.txt",
 "74": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\reference_r.json",
 "75": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\book_r.txt",
 "76": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\table_gate_r.txt",
 "77": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\judge_r.py",
 "78": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\PLAN_SEPARATE_R.md",
 "79": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\CLAIMS_PLAN_SEPARATE_R.txt",
 "80": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\judge_r.txt",
 "81": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\plan_gate_r.txt",
 "82": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\calls_r.json",
 "83": "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\returns_r.json"
}.items()}
print("Source: current 28I working session. 46..81 follow first audit 1..45. Shell invocations as submitted, new filenames from patch events.")
eq("logged operations",len(ops),36)
eq("captured Python return tails",len(tails),8)
hits=[]
traces={}
def add(p,i):
    traces.setdefault(str(p).replace('/',chr(92)),set()).add(str(i))
for i,file in items.items():
    add(file,"C%02d"%i)
for no,event in enumerate(ops,46):
    s=event.get("cmd","")
    for name in event.get("add",[]):
        where=(base.parent/"aux_28i") if no<55 else base
        add(where.relative_to(root)/name,no)
    for path in re.findall(r"'([^'\n]*)'",s):
        if path.startswith(("cl","C:"+chr(92))) and chr(92) in path:
            add(path,no)
    tokens=re.findall(r"(?:^|\n|[;|&])\s*(?:rm|del|move|rmdir|erase|ren|rd|mv|Remove-Item|Set-Content|Clear-Content|Move-Item|Rename-Item|Stop-Process|Start-Process|ssh|sftp|scp|rsync|sudo|kill|taskkill|sh|bash|curl|Invoke-WebRequest|git\s+(?:reset|push|clean))(?=\s|$)",s,re.I)
    hits.extend(tokens)
    print(no,event.get("add",s.split(" ",1)[0]),"observed matches=",tokens,"expected=[]")
    if s.startswith("python "):
        eq("exit record "+str(no),tails[event["tag"]].splitlines()[-1],"exit observed=0 expected=0")
eq("remote/destructive shell commands",hits,[])
for i in (45,48,57,63,65,66,68,69,70,77):
    tree=ast.parse((root/items[i]).read_text(encoding="utf-8-sig"))
    calls=[(z.lineno,ast.unparse(z.func)) for z in ast.walk(tree)
           if isinstance(z,ast.Call) and isinstance(z.func,ast.Attribute) and
           z.func.attr in ("run","Popen","system","remove","unlink","rename","kill","rmtree","send","connect","write_bytes","write_text","open","glob","rglob")]
    print("manual review",items[i],calls)
for name in ("audit_r.py","records/audit_r.txt","records/premises_r.tsv","records/calls_r.json","records/returns_r.json"):
    add(base.relative_to(root)/name,"cutoff+")
print("Scope exclusions: gate internals, standard modules, non-shell in-memory steps, final document after cutoff.")
for i,h in [(71,"6eb805901f73e409d3b081221421d8e6809e332a5a0f2bde4ab6ae21319a83e1"),(75,"edd5c3e084cad20772a7e1e657d0c50f476895461554286bb1e8dd134eb06e10"),(80,"120cc87b30f1930a3650f6f01f3101cccbe28dfca8cb463a5cb2801ae12052bd")]:
    b=bound(root/items[i],h)
    text=b.decode("utf-16" if b.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8-sig")
    lines=text.splitlines()
    print("local output",items[i],"lines",len(lines),"comparison lines",sum("observed=" in t and "expected=" in t for t in lines))
    for j,line in enumerate(lines,1):
        if re.search(r"^(?:before 20|after 20|[a-z]+ compared leaves|REFERENCE CHECKED|PASS R2|[a-z]+ exact serialization|codes observed|I\d[a-z]? observed=|positive observed|[a-z]+ seeds observed)",line):
            print(j,line)
def tag(i):
    if i in (1,2,7,8,40,60,61,62,64,67):return "前提","0"
    if i in (46,47,49,50,51,54,71):return "前提","1"
    if i in (12,13,14,15,34,45,65,66,69,72,73,74,75,76,77,78,79,80,81,83):return "前提","2"
    if i in (55,58,59,82):return "前提","3"
    if i in (53,56):return "背景","前段首报"
    return "工具","固化、审阅或扫描"
invert={v:k for k,v in items.items()}
with (out/"premises_r.tsv").open("x",encoding="utf-8",newline="") as f:
    print("作用","陈述或用途","位置","调用或绑定",sep="\t",file=f)
    for p,ix in sorted(traces.items()):
        print(*tag(invert.get(p)),p,",".join(sorted(ix)),sep="\t",file=f)
print("Path count",len(traces))
bound(Path(__file__),sys.argv[1])
