#!/usr/bin/env python3
"""M5 error and calibration log (session 防错架构, approved by the owner 2026-12-05 11:03).

One row per recorded error, one row per sealed probability. Counting is by mechanism class (where the wrong
content came from), not by surface wording, so research-core section 8 ("second count -> change") can fire.

usage:
  python3 error_log.py add --session S --line L --cls C --reached R --caught K --stopped M --note "..."
  python3 error_log.py counts [--since YYYY-MM-DD]
  python3 error_log.py calib --session S --file F --prediction "..." --prob P [--outcome "..."]
Files live beside this script: ERROR_LOG.tsv, CALIBRATION_LOG.tsv. Rows are only appended, never edited;
a correction is a new row whose note starts with "corrects #<id>".
"""
import argparse, csv, datetime, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ELOG = os.path.join(HERE, "ERROR_LOG.tsv")
CLOG = os.path.join(HERE, "CALIBRATION_LOG.tsv")
CLASSES = {
    "A1": "number not taken from the primary file", "A2": "attribution (who said / who decided) not verbatim",
    "A3": "status or history stated without checking", "A4": "universal negative without exhaustive search",
    "B": "same name, different quantity (aggregation / definition)",
    "C": "dispatch or text not derived from the bound code/spec/governing text",
    "D": "check that cannot fail", "E": "hand-made atom: line number, count, location, time",
    "P": "fact kept in several copies, one updated", "F": "check-tool protocol", "G": "protected-name collision",
    "H": "order or role", "I": "conclusion stated wider than the evidence",
}
REACHED = {"frozen", "owner", "record", "stop", "sent", "review", "void"}
CAUGHT = {"self", "owner", "gate", "system", "peer", "executor", "xfamily"}
EHDR = ["id", "time", "session", "ledger_line", "class", "reached", "caught_by", "stopped_by", "note"]
CHDR = ["time", "session", "file", "prediction", "prob", "outcome"]


def now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def append(path, hdr, row):
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=hdr, delimiter="\t", lineterminator="\n")
        if new:
            w.writeheader()
        w.writerow(row)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    for k in ("session", "line", "cls", "reached", "caught", "stopped", "note"):
        a.add_argument("--" + k, required=True)
    c = sub.add_parser("counts")
    c.add_argument("--since", default="")
    k = sub.add_parser("calib")
    for x in ("session", "file", "prediction", "prob"):
        k.add_argument("--" + x, required=True)
    k.add_argument("--outcome", default="pending")
    o = ap.parse_args()
    if o.cmd == "add":
        bad = [n for n, v, s in (("cls", o.cls, CLASSES), ("reached", o.reached, REACHED), ("caught", o.caught, CAUGHT)) if v not in s]
        if bad:
            sys.exit(f"REFUSE unknown value for {bad}; classes: {sorted(CLASSES)}")
        old = rows(ELOG)
        rid = max(int(r["id"]) for r in old) + 1
        append(ELOG, EHDR, dict(id=rid, time=now(), session=o.session, ledger_line=o.line, **{"class": o.cls},
                                reached=o.reached, caught_by=o.caught, stopped_by=o.stopped, note=o.note))
        same = [r for r in old if r["class"] == o.cls]
        print(f"added #{rid} class {o.cls} ({CLASSES[o.cls]}); earlier rows in this class: {len(same)}")
        if same:
            print("SECOND-OR-LATER COUNT: research-core section 8 applies - change where this class's content originates, "
                  "not the surface wording; earlier ids: " + ",".join(r["id"] for r in same[-5:]))
    elif o.cmd == "counts":
        rs = [r for r in rows(ELOG) if r["time"] >= o.since]
        print(f"rows {len(rs)} (since {o.since or 'start'})")
        for cl, n in sorted(collections.Counter(r["class"] for r in rs).items()):
            sev = sum(1 for r in rs if r["class"] == cl and r["reached"] in ("frozen", "owner", "record"))
            stp = sum(1 for r in rs if r["class"] == cl and r["reached"] == "stop")
            print(f"{cl}\t{n}\tserious {sev}\tstops {stp}\t{CLASSES[cl]}")
    else:
        append(CLOG, CHDR, dict(time=now(), session=o.session, file=o.file, prediction=o.prediction, prob=o.prob, outcome=o.outcome))
        print("calibration row added")


if __name__ == "__main__":
    main()
