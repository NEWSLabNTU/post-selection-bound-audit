"""Check the document deliverables without reading results or importing the reader."""

from hashlib import sha256
from difflib import unified_diff
from pathlib import Path
import re
import sys


OUTPUT = Path(__file__).resolve().parents[1]
ROOT = OUTPUT.parent
BASE = ROOT / "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
DEV = ROOT / "cl436_womd_reader_implementation/s12/stage/dev33"
R3 = DEV / "governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md"
GROUPS = "ABCDEFGHI"


def read(path):
    return path.read_text(encoding="utf-8")


def split_table(line):
    return re.split(r"(?<!\\)\|", line)[1:-1]


def ids(text):
    return [int(i) for i in re.findall(r"^\| (\d{3}) · ", text, re.M)]


def blank_rows(text):
    return all(line.endswith("| □ |") for line in text.splitlines() if re.match(r"^\| \d{3} · ", line))


def check_receipt(path):
    receipt = read(path.with_name("CLAIMS_" + path.stem + ".txt"))
    expected = sha256(path.read_bytes()).hexdigest()
    actual = re.search(r"^draft sha256 after fill: (\w+)$", receipt, re.M).group(1)
    return (actual, receipt.splitlines()[-1]), (expected, "RESULT: PASS")


def index_differences(old, new):
    delta = [(i, a, b) for i, (a, b) in enumerate(zip(old.splitlines(), new.splitlines()), 1) if a != b]
    for i, a, b in delta:
        a_cells = [x.strip() for x in split_table(a)] if a.startswith("|") else []
        b_cells = [x.strip() for x in split_table(b)] if b.startswith("|") else []
        if a_cells:
            diffs = [(old_text, new_text) for old_text, new_text in zip(a_cells, b_cells) if old_text != new_text]
            print(f"index diff line {i}, row {a_cells[0][:3]}: {diffs!r}")
        else:
            print(f"index diff line {i}: {a!r} -> {b!r}")
    return [(i, re.match(r"^\| (\d{3})", a)[1] if a.startswith("|") else None) for i, a, _ in delta]


def publication_shape(record):
    """Synthetic display rule, independent of the reader or formal data."""
    if (record["seed"], record["eps"]) != record["support_identity"]:
        return None, None, "identity mismatch"
    rep, count = record["replaceable"], record["point"]
    if rep is None:
        return count, None, "support unverified"
    if not (0 <= count <= rep <= record["frame"]):
        return None, None, "inconsistent counts"
    return count, record["band"] if rep > 4 else None, "visible" if rep > 4 else "small cell"


def pair(checks, name, field, good, bad, predicate):
    key = field
    checks.append((name + " positive", bool(predicate(good)), True))
    checks.append((name + f" negative ({key})", bool(predicate(dict(good, **{key: bad}))), False))


def main():
    design = OUTPUT / "DESIGN_CL436_RESULTS_TABLES_r3.md"
    index = OUTPUT / "FIELD_INDEX_CL436_r3.md"
    allow = OUTPUT / "PUBLICATION_FIELD_ALLOWLIST_r3.md"
    plan = OUTPUT / "records/ACCEPTANCE_PLAN_r3.md"
    publication = read(allow)
    draft, rows = read(design), read(index)
    code = DEV / "womdr"
    candidate = read(code / "joint_main.py")
    spec = read(BASE)
    expected_rows = ids(spec) + ids(read(R3))
    actual_rows = ids(rows)
    group_titles = re.findall(r"^### ([A-I])\.", draft, re.M)
    widths = {len(split_table(line)) for line in rows.splitlines() if re.match(r"^\| \d{3} · ", line)}
    pub_locations = [
        s for s in ("joint/RESULTS.csv", "joint/READINGS.json", "joint/FORECASTS.csv",
                    "joint/THRESHOLDS.json", "joint/INTEGRITY.json")
        if s in candidate
    ]
    checks = [
        ("A1 tables", group_titles, list(GROUPS)),
        ("A2 row count and identity", (len(actual_rows), actual_rows == expected_rows), (285, True)),
        ("A2 positive complete IDs", len(set(actual_rows)) == len(actual_rows), True),
        ("A2 negative row removed", actual_rows[1:] == expected_rows, False),
        ("A2 structure", widths, {6, 9}),
        ("A3 named candidate outputs", len(pub_locations), 5),
        ("A4 blank results positive", blank_rows(rows), True),
        ("A4 blank results negative", blank_rows(rows.replace("| □ |", "| 1 |", 1)), False),
        ("A4 draft template cells", draft.count("| □ |"), 28),
        ("A5 project controls", all(k in draft for k in ("L_w≥32", "ρ", "两条入向", "空池", "CL168")), True),
        ("A6 science metadata", all(k in draft for k in ("F95", "A95", "A98", "AF", "mm", "探索", "遮蔽")), True),
        ("A7 blocker provenance", all(k in draft for k in ("D_agreement_exclusions.support", "C03", "未逐份全文")), True),
    ]
    checks.extend((f"{p.name} claims", *check_receipt(p)) for p in (design, index, allow, plan))
    for doc, digest in (
        ("DESIGN_CL436_RESULTS_TABLES.md", "4affc962a2c37cd9cfc8d09c74cd6223caa5555d6571f7b0225069a7a42fcefc"),
        ("FIELD_INDEX_CL436.md", "e83904cb15a606bc8e374751f86db1029ae4a8d4dad21f973221e3018dcb44d8"),
        ("CLAIMS_FIELD_INDEX_CL436.txt", "f7e4ae73f492f3ed513101688f5b4ae891f53dcb28bc3118a9d179e7b09c1e2c"),
        ("DESIGN_CL436_RESULTS_TABLES_r2.md", "54ae8cebef0a565377abb7617b8e11b967d9ca44c4bc01f32c8e5246f04f1d36"),
        ("FIELD_INDEX_CL436_r2.md", "b5c4d0c2aa398382885bb03d30329f198cb7dcb2e9e347e91c37cf489788a782"),
        ("CLAIMS_PUBLICATION_FIELD_ALLOWLIST_r2.txt", "67313502871190d90d14799fa170a5d53866b1d2bd20acd42b38034abc532953"),
        ("records/CLAIMS_ACCEPTANCE_PLAN_r2.txt", "8d7b6073d1dcf6d4992ca73726b9c71cee4ce890dda986e2cebc7c666aebcf5d"),
    ):
        checks.append((doc + " preserved", sha256((OUTPUT / doc).read_bytes()).hexdigest(), digest))
    old = read(OUTPUT / "FIELD_INDEX_CL436.md")
    delta = index_differences(old, rows)
    checks += [
        ("index same line count", len(rows.splitlines()), len(old.splitlines())),
        ("index changed rows", [i for _, i in delta if i], ["093", "094", "095", "113", "114", "115", "218", "221"]),
        ("index changed prose lines", [i for i, row in delta if row is None], [1, 6]),
        ("A2 methods row 129", "SA.noise.search[N1,δ].P_bar" in next(x for x in rows.splitlines() if x.startswith("| 129 ·")), True),
        ("145 candidate scope", ("H_vs_Hprime_spearman_support'] = int(rep.sum())" in candidate
                                 and "'A98_of_counts': b, 'support': n}, n)" in candidate), True),
        ("four source groups", all(x in publication for x in ("037–050", "086–128", "129–140", "179–201")), True),
        ("r3 main references", [name for name in (index.name, allow.name, plan.name, "SESSION_SCAN_04.txt") if name in draft],
         [index.name, allow.name, plan.name, "SESSION_SCAN_04.txt"]),
        ("r3 index references", [name for name in (design.name, allow.name) if name in rows], [design.name, allow.name]),
        ("r3 allowlist references", [name for name in (design.name, index.name) if name in publication], [design.name, index.name]),
        ("r3 plan script and transcript output", all(name in read(plan) for name in
            ("check_design_r3.py", "scan_codex_session_04.py", "SESSION_SCAN_04.txt", "DESIGN_CHECK_04.txt")), True),
    ]
    for current, content in ((design, draft), (index, rows), (allow, publication)):
        previous = current.with_name(current.name.replace("_r3.md", "_r2.md"))
        prior_lines = read(previous).splitlines()
        new_lines = content.splitlines()
        checks.append((current.name + " tables unchanged from r2",
                       [x for x in prior_lines if x.startswith("|")] == [x for x in new_lines if x.startswith("|")], True))
        print("\n".join(unified_diff(prior_lines, new_lines, fromfile=previous.name, tofile=current.name, n=0, lineterm="")))
    for i, fragment in ((218, "Keep longitudinal component only"), (221, "Exactly N6 action set")):
        spec_line = next(x for x in spec.splitlines() if x.startswith(f"| {i} ·"))
        index_line = next(x for x in rows.splitlines() if x.startswith(f"| {i} ·"))
        observed = split_table(index_line)[3].strip().replace(" [C01]", "")
        expected = split_table(spec_line)[2].strip()
        checks += [(f"{i} full definition", observed, expected),
                   (f"{i} local claim tag", fragment + " [C01];" in index_line, True)]
    items = read(code / "items18.py")
    for typ in ("VEHICLE", "PEDESTRIAN", "CYCLIST"):
        checks.append((f"candidate annotation type {typ}",
                       items.count("'" + typ + "'") >= 1 and rows.count("type_" + typ) == 2, True))
    for i, terms in (
        (1, ("原生输入", "模型")),
        (2, ("有占用槽", "L_w≥32")),
        (3, ("稳定性", "目的账本")),
        (4, ("注释", "置换")),
        (5, ("噪声", "原始 S0")),
        (6, ("供体", "空池")),
        (7, ("W4", "校正")),
        (8, ("预测", "披露")),
        (9, ("投影符号", "损失侧")),
    ):
        section = re.split(r"^### [A-I]\.", draft, flags=re.M)[i]
        checks.append((f"A1 {GROUPS[i-1]} question and comparison", all(s in section for s in terms), True))

    pair(checks, "A1 paper question", "question", {"question": "是否优于 CV？"}, "", lambda f: "CV" in f["question"])
    pair(checks, "A2 statistic to method", "method", {"method": "N1"}, "N1b", lambda f: f["method"] == "N1")
    pair(checks, "A3 destination", "target", {"source": "original", "target": "eps1"}, "original",
         lambda f: f == {"source": "original", "target": "eps1"})
    pair(checks, "A5 donor denominator", "den", {"num": "with_pool", "den": "all"}, "with_pool",
         lambda f: f["num"] == "with_pool" and f["den"] == "all")
    pair(checks, "A6 absent companion band", "label", {"A95": "reading", "A98": None, "label": "unavailable"}, "agree",
         lambda f: f["A95"] and f["A98"] is None and f["label"] == "unavailable")
    pair(checks, "A7 cited risk", "key", {"key": "D_agreement_exclusions.support"}, "",
         lambda f: f["key"] and f["key"] in candidate + publication and f["key"] in draft)
    pair(checks, "gate upper", "upper", {"upper": -1}, 0, lambda f: f["upper"] < 0)
    pair(checks, "gate cap", "F", {"C": 99, "F": 1}, 2, lambda f: f["F"] <= (f["C"] + f["F"]) // 100)
    pair(checks, "shared draws", "W4_ids", {"W1_ids": (0, 1), "W2_ids": (0, 1), "W4_ids": (0, 1)}, (1, 0),
         lambda f: f["W1_ids"] == f["W2_ids"] == f["W4_ids"])
    pair(checks, "wave 2 V", "V_seed", {"V_seed": "08", "PTU_wave": 1}, "07",
         lambda f: f["V_seed"] == "08" and f["PTU_wave"] == 1)
    pair(checks, "N1 prefix", "N1_unit", {"N1_unit": "slot", "N1": 32, "N1b": 448}, "window",
         lambda f: f["N1_unit"] == "slot" and f["N1"] == 32 and f["N1b"] == 448)
    pair(checks, "paired abstain and direction", "target", {"abstain_gain": 0, "target": "perturbed"}, "original",
         lambda f: f["abstain_gain"] == 0 and f["target"] == "perturbed")
    pair(checks, "retest witness", "upper", {"upper": -1, "missing_other": True}, None,
         lambda f: f["upper"] is not None and f["upper"] < 0)
    pair(checks, "forecast level", "forecast_level", {"official": "A95", "forecast_level": "AF"}, "A95",
         lambda f: f["official"] == "A95" and f["forecast_level"] == "AF")
    pair(checks, "two-pass interpretation", "label", {"passers": 2, "label": "two of three", "noise_reading": None}, None,
         lambda f: f["passers"] == 2 and f["label"] == "two of three" and f["noise_reading"] is None)
    pair(checks, "S1 small-cell action count", "action_n", {"support": 4, "action_n": None}, 10,
         lambda f: f["support"] == 4 and f["action_n"] is None)
    pair(checks, "S1 L denominator", "L_den", {"L_den": "D<-1mm", "K_den": "abs(D)>1mm"}, "abs(D)>1mm",
         lambda f: f["L_den"] == "D<-1mm" and f["K_den"] == "abs(D)>1mm")
    cell = {"seed": 6, "eps": 0.1, "support_identity": (6, 0.1),
            "frame": 9, "replaceable": 5, "point": 0, "band": (0, 0)}
    checks += [
        ("145 five replaceable with zero exclusions", publication_shape(cell), (0, (0, 0), "visible")),
        ("145 four replaceable with full frame above four", publication_shape(dict(cell, replaceable=4)), (0, None, "small cell")),
        ("145 unknown support", publication_shape(dict(cell, replaceable=None)), (0, None, "support unverified")),
        ("145 wrong support identity", publication_shape(dict(cell, support_identity=(7, 0.1))), (None, None, "identity mismatch")),
    ]
    different = 0
    for name, actual, expected in checks:
        match = actual == expected
        print(f"{name}: expected {expected!r} | observed {actual!r} | {'MATCH' if match else 'DIFFERENT'}")
        different += not match
    print(f"checks {len(checks)}, different {different}")
    return int(bool(different))


if __name__ == "__main__":
    sys.exit(main())
