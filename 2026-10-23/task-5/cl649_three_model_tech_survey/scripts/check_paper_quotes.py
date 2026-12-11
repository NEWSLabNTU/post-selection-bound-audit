#!/usr/bin/env python3
"""CL649: check that every paper quote in a facts JSON occurs verbatim in the pdftotext output.

A fact is a paper fact when its "file" starts with "refs/". Whitespace runs are collapsed on both
sides before matching. Prints observed vs expected and exits 1 on any quote not found.

usage: check_paper_quotes.py <facts.json> <out.tsv>
"""
import json
import re
import sys

TXT = r"D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt"


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def main():
    facts_path, out = sys.argv[1], sys.argv[2]
    with open(TXT, "r", encoding="utf-8", errors="replace") as f:
        lines = f.read().split("\n")
    whole = norm(" ".join(lines))
    with open(facts_path, "r", encoding="utf-8-sig") as f:
        facts = json.load(f)
    rows, n = [], [0, 0, 0]
    for fact in facts:
        if not str(fact.get("file") or "").startswith("refs/"):
            continue
        n[0] += 1
        q = norm(fact.get("quote") or "")
        if not q:
            n[2] += 1
            rows.append((fact["id"], "NO_QUOTE", "", ""))
            continue
        count = whole.count(q)
        first = ""
        for i, line in enumerate(lines):
            if q in norm(line):
                first = str(i + 1)
                break
        if count:
            n[1] += 1
            rows.append((fact["id"], "FOUND", f"count={count} first_single_line_hit={first or 'spans lines'}", q))
        else:
            n[2] += 1
            rows.append((fact["id"], "NOT_FOUND", "", q))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("id\tstatus\tdetail\tquote\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print(f"paper_facts={n[0]} found={n[1]} (expected {n[0]}) not_found_or_no_quote={n[2]} (expected 0)")
    for r in rows:
        if r[1] != "FOUND":
            print("  ", "\t".join(r))
    sys.exit(1 if n[2] else 0)


if __name__ == "__main__":
    main()
