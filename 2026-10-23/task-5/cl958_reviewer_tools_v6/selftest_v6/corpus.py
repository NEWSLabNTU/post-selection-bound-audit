from common import *
from zipfile import ZipFile
import json

def a2():
    base = BOUND["C16"].read_text(encoding="utf-8").splitlines()
    report, ruling = map(rel, (BOUND["C17"], BOUND["C21"]))
    for state in ("bad", "corrected"):
        lines = base.copy()
        lo, pt = ("0.111", "零") if state == "bad" else ("0.110", "−0.019")
        lines[75] = lines[75].replace("0.111 至 1.781", lo+" 至 1.781 [C91]").replace("点值为零", "点值为"+pt+" [C92]")
        if state == "corrected":
            lines[71] = lines[71].replace("负责人已裁定不为它改读取器", "审查方建议不为它改读取器")
            lines[71] += " 关于 r3 的冻结，负责人原话是“冻结” [C93]。"
        lines.insert(1, "Kind: supplement")
        data = claims_add("\n".join(lines)+"\n",
            fr"C91 | value | {report} | 29 | ^(?:[^\|]*[\|]){{9}}\s*([-\d.]+) | {lo} | lower | single",
            fr"C92 | value | {report} | 26 | ^(?:[^\|]*[\|]){{8}}\s*([-\d.]+) | {pt} | point | per-system",
            f'C93 | ruling | {ruling} | 7 | contains "冻结"')
        f = write(WORK/"a2"/state, BOUND["C16"].name, data)
        code, obs = gate(f, "a2_"+state)
        wanted = state == "bad"
        for key in ("P1 C91:", "P1 C92:", "P3 line 73:"):
            eq("A2 "+state+" "+key, any(x.startswith(key) for x in obs), wanted)
        eq("A2 valid additional claims", [x for x in obs if re.search(r"claim C9[123] failed|P1 line 77:",x)], [])
        if wanted:
            eq("A2 rejection", code, 1)

def a6():
    original = BOUND["C36"].read_text(encoding="utf-8").splitlines()
    for state in ("bad", "plan", "none"):
        lines = original.copy()
        if state == "plan":
            lines[40] = lines[40].replace("[C05]", "[C90]").replace("改用窗口等权；", "改用窗口等权 [C90]；")
            lines[41] = "- P3 七项的应失败情形由验收计划给出 [C90]。"
        if state == "none":
            lines = [re.sub(r"^Action: run.*", "Action: none", ln) for ln in lines]
        data = "\n".join(lines)+"\n"
        if state == "plan":
            data = claims_add(data, "C90 | plan | A6")
        f = write(WORK/"a6"/state, BOUND["C36"].name, data)
        code, obs = gate(f, "a6_"+state)
        for n, expected in [(41, "P10"), (42, "P11")]:
            matched = [x for x in obs if re.search(fr"^P1[01] line {n}:",x)]
            if state == "bad":
                eq(f"A6 {state} {n}", any(x.startswith(expected) for x in matched), True)
                eq("A6 refusal", code, 1)
            else:
                eq(f"A6 {state} {n}", matched, [])
        if state == "none":
            copy = write(WORK/"a6/v5", f.name, data)
            old = gate(copy, "a6_none_v5", V5)
            eq("A6 none/v5", (code, obs), old)

def a3():
    rows = []
    for cid, kind in (("C18","supplement"),("C19","version-page"),("C20","erratum"),("C21","ruling"),("C22","ruling")):
        src = BOUND[cid]
        data = src.read_text(encoding="utf-8").splitlines()
        data.insert(1, "Kind: "+kind)
        f = write(WORK/"a3"/cid, src.name, "\n".join(data)+"\n")
        _, obs = gate(f, "a3_"+cid)
        for line in obs:
            m = re.match(r"(P[234]) line (\d+): .*? \| (.*)",line)
            if m:
                rows.append((cid,m[1],int(m[2])-1,m[3]))
        print("A3", cid, "observed", [sum(r[:2] == (cid,k) for r in rows) for k in ("P2","P3","P4")],
              "expected descriptive, no threshold")
    (REC/"a3_rows.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf-8")

def a4():
    corpus = [(str(BOUND[c].relative_to(ROOT)),BOUND[c].read_bytes()) for c in ("C23","C17")]
    stage = BOUND["C21"].parent/"staging/push_cl909_womd_addendum05"
    design = stage/"cl904_registration_supplement_displacement_r2/DESIGN_CL904_DISPLACEMENT_SHARE_20261204.md"
    corpus.append((str(design.relative_to(ROOT)),design.read_bytes()))
    desired = {"U5": ["GATE_CL903_CL900_DELIVERY.md","REVIEW_CL915_HELDOUT_SUPPLEMENT.md",
                        "GATE_CL916_REVIEW_HELDOUT_SUPPLEMENT.md","GATE_CL929_CHECK_OF_CL928_v2.md"],
               "K3": ["GATE_CL938_WHOLE_DOCUMENT_CHECK.md","WALK_CL943_HELDOUT_V1_1_FREEZE_PUSH_20261205.md",
                      "EVIDENCE_CL943_HELDOUT_V1_1_20261205.md"]}
    for archive, names in desired.items():
        path = BOUND["C23"].parent/"replay_stage"/(archive+".zip")
        with ZipFile(path) as z:
            for name in names:
                member, = [n for n in z.namelist() if n.endswith("/"+name)
                           and not re.search(r"truth|真值|sealed|封存|confirmation|judgement|(?:^|/)cl\d+s_|_s/",n,re.I)]
                corpus.append((str(path.relative_to(ROOT))+"!"+member,z.read(member)))
    for i,(origin,data) in enumerate(corpus,1):
        name = Path(origin).name
        print("A4 input",i,origin, flush=True)
        results = []
        for script in (V5,V6):
            ver = "v5" if script==V5 else "v6"
            dest = WORK/"a4"/str(i)/ver
            dest.mkdir(parents=True)
            f = dest/name
            f.write_bytes(data)
            results.append(gate(f,f"a4_{i}_{ver}",script))
        eq("A4 exit and ordered flags "+name, results[1], results[0])
    eq("A4 population",len(corpus),10)
