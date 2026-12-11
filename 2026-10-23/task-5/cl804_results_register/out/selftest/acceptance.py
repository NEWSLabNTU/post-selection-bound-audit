"""Frozen A-stage acceptance runner. All fixtures are local to this directory."""
import contextlib
import csv
import io
import json
import runpy
import sys
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "records")]
import build_register as core
from input_snapshot import changes, snapshot
from make_tables import make
from validate_register import validate


def check(name, observed, expected):
    print(json.dumps(dict(case=name, observed=observed, expected=expected), ensure_ascii=False), flush=True)
    if observed != expected:
        raise AssertionError(name)


def fixture(name, updates=None, raw_header=None, bad_byte=False, extra=None):
    root = HERE / name
    folder = root / core.TASK / "sources" / "demo"
    folder.mkdir(parents=True)
    data = root / "example"
    data.mkdir()
    for filename, content in {
        "m.csv": "s,arm,v\n1,A,0.9215\n1,B,7.300\n",
        "m.json": '{"seeds":[{"v":1.2300e-03}]}',
        "m.txt": "note\nresult = -0.00\n",
        "m.md": "result = pending\n",
    }.items():
        (data / filename).write_bytes(content.encode())
    # Logical source retained independently of the specimen byte mutation.
    base = dict(zip(core.FIELDS, ["A", "DEMO", "误差", "Error", "E", "mm", "AutoBot", "nuPlan", "dev", "1",
                                   "descriptive", "none", "", "", "", "", "current", "-", "-", "-"]))
    rows = []
    for rid, filename, kind, loc, overrides in [
        ("A", "m.csv", "csv_cell", "column=v; where=s==1; where=arm==A", {}),
        ("B", "m.json", "json_key", "seeds.0.v", {"seed":"pooled"}),
        ("C", "m.txt", "text_line_regex", r"line=2; regex=result = (.*)", {"quantity_symbol":"-", "quantity_plain_zh":"偏差","quantity_plain_en":"Bias"}),
        ("D", "m.md", "report_line", r"line=1; regex=result = (.*)", {"status":"corrected", "superseded_by":"A"}),
        ("F", "m.csv", "csv_cell", "column=v; where=arm==B", {"status":"superseded","superseded_by":r"T5\example\m.txt"}),
    ]:
        r = dict(base, row_id=rid, source_path=core.ref(root, data / filename),
                 source_sha256=core.sha((data / filename).read_bytes()), locator_kind=kind, locator=loc, **{})
        r.update(overrides)
        rows.append(r)
    for i, field, val in updates or []:
        rows[i][field] = val
    if extra:
        extra(data)
    if bad_byte:
        path = data / "m.csv"
        path.write_bytes(path.read_bytes().replace(b"0.9215", b"0.9216"))
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, core.FIELDS)
    writer.writeheader()
    writer.writerows(rows)
    text = buffer.getvalue()
    if raw_header:
        text = text.replace(raw_header[0], raw_header[1], 1)
    (folder / "RESULT_SOURCES.csv").write_bytes(text.encode())
    (folder / "NOTES.md").write_bytes(b"synthetic")
    return root


def run(name, **params):
    root = fixture(name, **params)
    out = root / "result"
    rows, _, _, _ = core.build(root, out)
    return root, out, rows


def main():
    root = fixture("baseline")
    out = root / "result"
    before = snapshot(root)
    rows, _, _, _ = core.build(root, out)
    check("P1 header, enums", [r["row_check"] for r in rows], ["PASS"] * 5)
    check("P2 exact source digests", validate(root, out)[1], [])
    check("P4 four unique locators / P5 lexical fidelity", [r["value_text"] for r in rows],
          ["0.9215", "1.2300e-03", "-0.00", "pending", "7.300"])
    check("P5 typed number or blank", [r["value"] for r in rows], ["0.9215","0.0012300","-0.00","","7.300"])
    check("P6 resolved replacements", [r["row_check"] for r in rows[3:]], ["PASS","PASS"])
    check("tables bilingual", make(root, out), 2)
    for lang, measure in [("en","Error"),("zh","误差")]:
        table = (out / "tables" / f"AutoBot_nuPlan_dev_{lang}.md").read_text(encoding="utf8")
        check(f"tables {lang} literals, provenance, historical exclusion, gap",
              [s in table for s in [measure, "0.9215", "1.2300e-03", "—", " · A\n", " · B\n", " · C\n", " · D\n"," · F\n"]], [True]*7+[False]*2)
    check("P7 after normal pipeline", changes(before, snapshot(root)), [])
    changed = root / "example" / "m.txt"
    changed.write_bytes(changed.read_bytes().replace(b"note",b"Note"))
    check("P7 single byte changed", len(changes(before, snapshot(root))), 1)

    for name, field, value, code in [
        ("bad_status","status","final","invalid_status"),
        ("bad_nature","nature","final","invalid_nature"),
        ("bad_kind","locator_kind","magic","invalid_locator_kind"),
        ("multi_csv","locator","column=v; where=s==1","locator_multiple"),
        ("zero_csv","locator","column=v; where=s==5","locator_zero"),
        ("bad_scope","split","test","scope"),
        ("duplicate_id","row_id","B","row_id"),
    ]:
        _, out_bad, records = run(name, updates=[(0,field,value)])
        check(name, code in records[0]["row_check"].split("|"), True)
        check(name + " problem entry", code in (out_bad / "PROBLEMS.md").read_text(encoding="utf8"), True)
    _, _, records = run("bad_header", raw_header=("row_id,", "ROW_ID,"))
    check("P1 header drift", all("header" in r["row_check"] for r in records), True)
    _, _, records = run("bad_digest", bad_byte=True)
    check("P2 changed source", records[0]["row_check"], "digest_mismatch")

    for case, path in [("pattern",r"T5\x_sealed\a.csv"), ("suffix",r"T5\x_s\a.csv"),
                       ("judgement",r"T5\A_jUdGeMeNt\a.csv"), ("escape",r"T5\..\a.csv")]:
        protected_root = fixture("guard_" + case, updates=[(0, "source_path", path)])
        seen = []
        def audit(event, args):
            if event == "open" and isinstance(args[0], str):
                seen.append(args[0])
        sys.addaudithook(audit)
        protected_output = protected_root / "result"
        records, _, _, _ = core.build(protected_root, protected_output)
        validate(protected_root, protected_output)
        make(protected_root, protected_output)
        snapshot(protected_root)
        normalized = (protected_root / path[3:]).resolve()
        opens = sum(Path(p).absolute() == normalized for p in seen)
        check("P3 " + case, [records[0]["row_check"], opens],
              ["path_invalid" if case == "escape" else "protected_path", 0])
    for name, loc, code in [("no_group", "line=2; regex=result", "locator_groups"),
                            ("two_groups", "line=2; regex=(result) = (.*)", "locator_groups"),
                            ("multi_regex", r"line=2; regex=(0)", "locator_multiple"),
                            ("zero_regex", r"line=1; regex=(result)", "locator_zero")]:
        _, _, records = run(name, updates=[(2,"locator",loc)])
        check("P4 " + name, records[2]["row_check"], code)
    _, _, records = run("missing_json", updates=[(1,"locator","seeds.9.v")])
    check("P4 missing JSON key", records[1]["row_check"], "locator_zero")

    r, o, records = run("rounding")
    with (o / "RESULTS_REGISTER.csv").open("r", encoding="utf8", newline="") as f:
        edited = list(csv.DictReader(f))
    edited[0]["value_text"] = "0.92"
    bad_dir = r / "tampered"
    bad_dir.mkdir()
    core.write_csv(bad_dir / "RESULTS_REGISTER.csv", core.COLUMNS, edited)
    with mock.patch.object(core, "ROOT", r), mock.patch.object(sys, "argv", ["validate_register.py","--output",str(bad_dir)]):
        try:
            runpy.run_path(str(HERE.parent / "validate_register.py"), run_name="__main__")
        except SystemExit as e:
            check("P5 tampered register CLI exit", e.code, 1)
    check("P5 exact row named", "record 1 A value_text" in validate(r,bad_dir)[1][0], True)
    # F originally differs from A by historical status; make a controlled collision with B.
    r, o, records = run("duplicate_current", updates=[(1,"seed","1")])
    check("P6 both duplicate rows", [v["row_check"] for v in records[:2]], ["duplicate_current"]*2)
    make(r,o)
    table = (o / "tables" / "AutoBot_nuPlan_dev_en.md").read_text(encoding="utf8")
    check("P6 neither duplicate appears", [s in table for s in [" · A\n"," · B\n"]], [False,False])
    _, _, records = run("missing_replacement", updates=[(3,"superseded_by","missing")])
    check("P6 unresolved correction", records[3]["row_check"], "superseded_by")
    print("RESULT: PASS")


if __name__ == "__main__":
    main()

