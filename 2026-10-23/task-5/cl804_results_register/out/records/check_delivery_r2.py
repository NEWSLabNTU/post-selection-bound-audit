"""Check saved rendered coordinates against row IDs and literal values, report collision owners."""
import csv
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

out = Path(__file__).resolve().parents[1]
R = out / "records"
read = lambda p: p.read_text(encoding="utf8")
with (out/"RESULTS_REGISTER.csv").open(encoding="utf8",newline="") as f:
    rows = list(csv.DictReader(f))
def symbol(r):
    return r["quantity_symbol"] if r["quantity_symbol"] not in ("","-") else r["quantity_plain_zh"]
def label(r, lang):
    s = r["quantity_plain_"+lang]
    if r["quantity_symbol"] not in ("","-"):
        s += " ("+r["quantity_symbol"]+")"
    if r["unit"] not in ("","-"):
        s += " ["+r["unit"]+"]"
    return s
def unquote(s):
    return html.unescape(s).replace("\\\\","\\")
def unpack(line):
    return [unquote(x.strip(" ")) for x in line[1:-1].split("|")]

owners = {}
admission = json.loads(read(R/"B_admission.json"))
owner_counts = {}
for session, names in admission["sessions"].items():
    if "RESULT_SOURCES.csv" not in names:
        owner_counts[session] = 0
        continue
    with (out.parent/"sources"/session/"RESULT_SOURCES.csv").open(encoding="utf-8-sig",newline="") as f:
        ids = [r["row_id"] for r in csv.DictReader(f)]
    owner_counts[session] = len(ids)
    owners.update(dict.fromkeys(ids,session))
accepted = {r["row_id"]:r for r in rows if r["status"]=="current" and r["row_check"]=="PASS"}
problem = [r for r in rows if r["row_check"]!="PASS"]
groups = defaultdict(list)
for r in problem:
    groups[(symbol(r),r["model"],r["dataset"],r["split"],r["seed"])].append(r["row_id"])
details = [{"key":k,"ids":ids,"sessions":sorted({owners[i] for i in ids})} for k,ids in groups.items()]
checks = {}
for lang in ("en","zh"):
    lines = read(out/"tables_r2"/("AutoBot_nuPlan_dev_"+lang+".md")).splitlines()
    grid = [unpack(s) for s in lines if s.startswith("|")]
    coords = {(r[0],h):v for r in grid[2:] for h,v in zip(grid[0][1:],r[1:]) if v!="—"}
    seen = set()
    discrepancies, label_differences = [], []
    for s in lines:
        if not s.startswith("- "):
            continue
        name,heading,rid = [unquote(v) for v in s[2:].rsplit(" · ",2)]
        r = accepted[rid]
        expected_heading = (("Summary " if lang=="en" else "汇总 ") if r["seed"] in ("pooled","3seed_mean") else
                            ("Seed " if lang=="en" else "种子 ")) + r["seed"]
        if (rid in seen or heading != expected_heading or coords.get((name,heading)) != r["value_text"]):
            discrepancies.append(rid)
        if name != label(r,lang):
            label_differences.append({"row_id":rid,"printed":name,"submitted":label(r,lang)})
        seen.add(rid)
    checks[lang] = {"rendered_cells":len(coords),"references":len(seen),"untraced":sorted(set(accepted)^seen),
                    "coordinate_or_value_errors":discrepancies,"label_variants":label_differences}
parsed = [json.loads(s) for s in read(R/"A_first.txt").splitlines() if s.startswith("{")]
diagnostics = read(R/"B_validate_register.txt").splitlines()
reported_ids = {s.split(": duplicate_current ")[0].rsplit(" ",1)[1] for s in diagnostics[:-1] if ": duplicate_current " in s}
by_owner = Counter(owners[r["row_id"]] for r in problem)
result = {"session_rows":owner_counts,"collision_groups":len(details),"affected_sessions":by_owner,
          "details":details,"a_cases":len(parsed),"a_matching":sum(i["observed"]==i["expected"] for i in parsed),
          "validator_line_count_excluding_summary":len(diagnostics)-1,
          "validator_exact_problem_ids":reported_ids=={r["row_id"] for r in problem},
          "tables":checks}
with (R/"delivery_check_r2.json").open("x",encoding="utf8") as f:
    json.dump(result,f,indent=2,ensure_ascii=False)
print(json.dumps({k:v for k,v in result.items() if k not in ("details","tables")},ensure_ascii=False))
for l,c in checks.items():
    print(l,json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in c.items()}))
    if c["label_variants"]:
        print(json.dumps(c["label_variants"][:2],ensure_ascii=False))

