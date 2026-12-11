"""B1–B4, using CLI outputs and the saved A2/A3 observations for this revision."""
from common import *
from collections import Counter
import csv
import json

def deletion_disabled():
    import runpy
    def deny_delete(event, args):
        if event in ("os.remove","os.rmdir"):
            raise PermissionError("B1: deletion disabled")
    sys.addaudithook(deny_delete)
    sys.argv = sys.argv[2:]
    runpy.run_path(sys.argv[0], run_name="__main__")

def b1():
    for version, script in (("original",HERE.parent/"new_folder.py"),("r3",HERE/"new_folder.py")):
        directory = WORK/"b1"/version
        directory.mkdir(parents=True)
        for number, suffix in enumerate(("first","second"),1):
            code, msg = run(Path(__file__),["--deny-delete",script,"--root",directory,suffix],f"b1_{version}_{number}")
            if version == "r3":
                eq(f"B1 revised create {number}",(code,msg.strip()),(0,str(number)))
            else:
                eq(f"B1 original failure {number}",code!=0,True)
                eq(f"B1 original cause {number}",("deletion disabled" if number==1 else "allocation in progress") in msg,True)
        entries = sorted(p.name for p in directory.iterdir())
        if version=="r3":
            eq("B1 root exact entries",entries,["cl1_first","cl2_second"])
            eq("B1 both directories",all(p.is_dir() for p in directory.iterdir()),True)
        else:
            eq("B1 original left lock",".new_folder.lock" in entries,True)

def b2():
    original = json.loads((HERE.parent/"records/a3_rows.json").read_text(encoding="utf-8"))
    revised = json.loads((REC/"a3_rows.json").read_text(encoding="utf-8"))
    old, new = Counter(map(tuple,original)), Counter(map(tuple,revised))
    removed, added = old-new,new-old
    lines = ["source\trule\told\tnew\tdelta"]
    for cid in ("C18","C19","C20","C21","C22"):
        for rule in ("P2","P3","P4"):
            vals = [sum(n for row,n in data.items() if row[:2]==(cid,rule)) for data in (old,new)]
            lines.append(f"{cid}\t{rule}\t{vals[0]}\t{vals[1]}\t{vals[1]-vals[0]}")
    print("\n".join(lines))
    write(REC,"b2_counts.tsv","\n".join(lines)+"\n")
    with (HERE.parent/"records/a3_dispositions.tsv").open(encoding="utf-8") as file:
        prior = {(r["corpus"],r["rule"],int(r["original_line"]),r["sentence"]):r["disposition"]
                 for r in csv.DictReader(file,delimiter="\t")}
    costs = Counter((cid,prior[(cid,rule,n,s)]) for cid,rule,n,s in revised)
    kinds = ("value","ruling","nonvalue","改写")
    cost_table = ["corpus\t"+"\t".join(kinds)]
    for cid in ("C18","C19","C20","C21","C22"):
        cost_table.append("\t".join([cid,*(str(costs[cid,k]) for k in kinds)]))
    write(REC,"a3_cost_r3.tsv","\n".join(cost_table)+"\n")
    write(REC,"b2_changes.json",json.dumps({"removed":list(removed.elements()),"added":list(added.elements())},
                                         ensure_ascii=False,indent=2))
    for phrase,want in (("## 负责人原话",2),("由负责人裁定",3),("负责人没有裁定",1)):
        count = lambda data: sum(n for row,n in data.items() if row[1]=="P3" and phrase in row[3])
        eq("B2 old "+phrase,count(old),want)
        eq("B2 revised "+phrase,count(new),0)
    eq("B2 r11 paraphrase flagged",any(row[1]=="P3" and "负责人随后决定论文英文句子待定" in row[3] for row in new),True)
    eq("B2 r3 paraphrase flagged",any(f.startswith("P3 line 73:") and "负责人已裁定不为它改读取器" in f
        for f in flags((REC/"a2_bad.txt").read_text(encoding="utf-8"))),True)

def b3():
    lines = BOUND["C36"].read_text(encoding="utf-8").splitlines()
    lines[40]=lines[40].replace("[C05]","[N90]").replace("改用窗口等权；","改用窗口等权 [N90]；")
    lines[41]=lines[41].replace("写明的应失败情形；","写明的应失败情形 [N90]；").replace("[N04]","[N90]")
    decl = "N90 | nonacceptance | 此句描述检查规则"
    data = claims_add("\n".join(lines)+"\n",decl)
    f = write(WORK/"b3",BOUND["C36"].name,data)
    code,obs = gate(f,"b3_real")
    eq("B3 CL949 refusal",code,1)
    eq("B3 line 41 P10",any(s.startswith("P10 line 41:") for s in obs),True)
    cited = [s for s in obs if s.startswith("P11 line 42:") and "写明的应失败情形" in s]
    eq("B3 line 42 governing line only",len(cited)==1 and "needs governing line" in cited[0],True)
    f = write(WORK/"b3","descriptive.md",draft("本段举例说明应失败的情况 [N90]。",
        [decl,f"C01 | exec | {rel(V6)} | {sha(V6)}"],action="run"))
    eq("B3 descriptive gate",gate(f,"b3_descriptive"),(0,[]))
    raw=(REC/"b3_descriptive.txt").read_text(encoding="utf-8")
    eq("B3 receipt reason","N90 NONACCEPTANCE 此句描述检查规则" in raw,True)

def b4():
    outcomes=[]
    for label,script in (("v5",V5),("r3",V6)):
        dest = WORK/"b4"/label
        dest.mkdir(parents=True)
        f = dest/DISPATCH.name
        f.write_bytes(DISPATCH.read_bytes())
        result = gate(f,"b4_"+label,script)
        outcomes.append(result)
    before,after = [Counter(flags_) for _,flags_ in outcomes]
    extra = after-before
    summary = {"v5_exit":outcomes[0][0],"r3_exit":outcomes[1][0],"v5_flags":sum(before.values()),
               "r3_flags":sum(after.values()),"added_count":sum(extra.values()),"removed_count":sum((before-after).values()),
               "added":list(extra.elements()),"previous_v6_added":15}
    print("B4 descriptive",json.dumps(summary,ensure_ascii=False))
    write(REC,"b4_delta.json",json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=="__main__":
    if sys.argv[1:2] == ["--deny-delete"]:
        deletion_disabled()
    else:
        for fn in (b1,b2,b3,b4):
            fn()
        print("B1 through B4 complete")

