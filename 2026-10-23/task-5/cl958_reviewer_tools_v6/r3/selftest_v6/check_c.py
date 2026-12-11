"""Supplement 04. Exercise the real gate on u8/u9 and index actual A3/C3 receipts."""
from collections import Counter
import json
import shutil
from common import *

PROBES = ROOT/"cl961_keyan2_v6_r2_probe"
PRIOR = HERE.parent/"r2"/"records"

def verify(label, source, content, expected_code, uncovered=(), absent=(), claim_error=None, wrong_round=False):
    directory = WORK/"c1"/label
    directory.mkdir(parents=True)
    dest = directory/source.name
    if content is None:
        shutil.copyfile(source,dest)
    else:
        dest.write_text(content,encoding="utf-8")
    code,diagnostics = gate(dest,"c1_"+label)
    eq(label+" exit",code,expected_code)
    missing = [s.split(" | ",1)[0].split("uncovered literal ",1)[1] for s in diagnostics if "uncovered literal " in s]
    eq(label+" uncovered",missing,list(uncovered))
    absent_values = [s.split(" | ",1)[0].split("named literal ",1)[1].removesuffix(" absent")
                     for s in diagnostics if "named literal " in s]
    eq(label+" absent",absent_values,list(absent))
    if claim_error:
        eq(label+" invalid declaration",claim_error in (REC/("c1_"+label+".txt")).read_text(encoding="utf-8"),True)
    if wrong_round:
        eq(label+" upper independently rounded",any(s.startswith("P1 C02:") and "expects 1.781" in s for s in diagnostics),True)

def c1():
    u8,u9 = PROBES/"u8.md",PROBES/"u9.md"
    verify("u8_original",u8,None,1,["1.780"])
    verify("u9_original",u9,None,1,["1.780","0.95"])
    def bind_upper(source, literal):
        data=source.read_text(encoding="utf-8").replace("至 1.780","至 "+literal).replace("[C01]","[C01][C02]")
        return claims_add(data,fr"C02 | value | {rel(BOUND['C17'])} | 29 | (1\.7806\d+) | {literal} | upper | ratio-of-means")
    verify("u8_fixed",u8,bind_upper(u8,"1.781"),0)
    verify("u8_inward",u8,bind_upper(u8,"1.780"),1,wrong_round=True)
    bound = bind_upper(u9,"1.781")
    def exemption(field):
        return bound.replace("N01 | nocode | 测试","N01 | nonvalue | "+field)
    verify("u9_named",u9,exemption("0.95 | 演示数"),0)
    verify("u9_wrong_name",u9,exemption("0.96 | 演示数"),1,["0.95"],["0.96"])
    verify("u9_old_syntax",u9,exemption("演示数"),1,["0.95"],claim_error="requires an N tag, named numbers and a reason")
    # One named list covers the zero phrase and a percentage displayed with Unicode glyphs.
    zero=draft("定义值为零，示例设为 −0.95％ [N01]。",["N01 | nonvalue | 零,-0.95% | 说明定义及演示参数"],kind="supplement")
    verify("zero_named",u9,zero,0)

def c2():
    data=[json.loads((p/"a3_rows.json").read_text(encoding="utf-8")) for p in (PRIOR,REC)]
    table=["source\tr2_P2\tr3_P2\tdelta"]
    for cid in ("C18","C19","C20","C21","C22"):
        old,new=[sum(row[0]==cid and row[1]=="P2" for row in rows) for rows in data]
        table.append(f"{cid}\t{old}\t{new}\t{new-old}")
    print("C2 descriptive, no threshold")
    print("\n".join(table))
    write(REC,"c2_counts.tsv","\n".join(table)+"\n")

def c3():
    cases={"a5_nonvalue_ok":("1.25",0),"a5_nonvalue_bad":("1.25",1),"a5_probability_ok":("75%",0),
           "a5_probability_wrong":("65%",1),"a5_probability_absent":("75%",1)}
    # Use the prior gate's emitted dispositions; keep original and migrated declarations side by side.
    inventory=set()
    for prefix in ("a2_","a3_C","a4_","a5_","a6_","a7_","b3_","b4_"):
        for p in PRIOR.glob(prefix+"*.txt"):
            if re.search(r"^N\d+ NONVALUE ",p.read_text(encoding="utf-8"),re.M):
                inventory.add(p.stem)
    eq("C3 prior fixtures",sorted(inventory),sorted(cases))
    table=["case\told declaration\tnew declaration\told exit\tnew exit"]
    for case,(named,code) in cases.items():
        before,after=[(p/"work/properties"/case/"note.md").read_text(encoding="utf-8") for p in (HERE.parent/"r2",HERE)]
        old, = re.findall(r"^N\d+ \| nonvalue \| .+$",before,re.M)
        new, = re.findall(r"^N\d+ \| nonvalue \| .+$",after,re.M)
        eq(case+" only declaration field changed",before.replace(old,new)==after,True)
        eq(case+" named list",new,old.replace("nonvalue | ","nonvalue | "+named+" | "))
        codes=[int(bool(flags((p/(case+".txt")).read_text(encoding="utf-8")))) for p in (PRIOR,REC)]
        eq(case+" prior/revised verdicts",codes,[code,code])
        table.append(f"{case}\t{old}\t{new}\t{codes[0]}\t{codes[1]}")
    write(REC,"c3_migrations.tsv","\n".join(table)+"\n")

if __name__=="__main__":
    c1()
    c2()
    c3()
    print("C1 through C3 complete")

