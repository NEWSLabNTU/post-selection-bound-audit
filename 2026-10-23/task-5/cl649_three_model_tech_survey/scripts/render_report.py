#!/usr/bin/env python3
"""CL649: render the report from template parts.

Template text cites facts as {{FACT-ID}}. Each token is replaced by a short source reference whose
line number comes from the resolved-anchor JSON files written by resolve_anchors.py. Nothing in the
report body carries a hand-typed line number for cloned code.

Fails (exit 1, no output written) on: a token whose id is unknown; a code fact without a resolved
line; an existing output file.

usage: render_report.py <out.md> <appendix_out.tsv> --parts p1.md p2.md ... --facts r1.json r2.json ...
"""
import json
import os
import re
import sys

LABEL = {"UniTraj": "UT", "MTR_official": "MTR官方", "DenseTNT": "DT原仓库", "M2I": "M2I",
         "NDPNet": "NDPNet", "beyond_accuracy": "BA仓库"}
TOKEN = re.compile(r"\{\{([A-Za-z0-9_.\-]+)\}\}")


def short(fact):
    if fact.get("repo") and fact.get("file") and fact.get("line"):
        parts = fact["file"].split("/")
        tail = "/".join(parts[-2:]) if len(parts) > 1 else parts[0]
        ref = f"@{fact['ref']}" if fact.get("ref") else ""
        return f"〔{LABEL.get(fact['repo'], fact['repo'])}{ref} {tail}:{fact['line']}〕"
    if fact.get("file") and str(fact["file"]).startswith("refs/"):
        sec = fact.get("section") or ""
        return f"〔论文 {sec}〕" if sec else "〔论文〕"
    if fact.get("source_url"):
        return f"〔网页 {fact['source_url']}〕"
    return None


def main():
    args = sys.argv[1:]
    out_md, out_tsv = args[0], args[1]
    i_parts, i_facts = args.index("--parts"), args.index("--facts")
    parts = args[i_parts + 1:i_facts]
    fact_files = args[i_facts + 1:]
    if os.path.exists(out_md) or os.path.exists(out_tsv):
        print("REFUSED: output exists")
        sys.exit(1)
    facts = {}
    dup = []
    for ff in fact_files:
        with open(ff, "r", encoding="utf-8") as f:
            for fact in json.load(f):
                if fact["id"] in facts:
                    dup.append(fact["id"])
                facts[fact["id"]] = fact
    text = "\n".join(open(p, "r", encoding="utf-8").read().rstrip("\n") + "\n" for p in parts)
    used, problems = [], []

    def sub(m):
        fid = m.group(1)
        fact = facts.get(fid)
        if fact is None:
            problems.append(f"unknown id {fid}")
            return m.group(0)
        ref = short(fact)
        if ref is None:
            problems.append(f"no resolvable source for {fid}")
            return m.group(0)
        if fid not in used:
            used.append(fid)
        return ref

    rendered = TOKEN.sub(sub, text)
    print(f"parts={len(parts)} fact_files={len(fact_files)} facts_loaded={len(facts)} duplicate_ids={len(dup)} "
          f"tokens_distinct_used={len(used)} problems={len(problems)} (expected 0)")
    for p in problems:
        print("  ", p)
    for d in dup:
        print("   duplicate id", d)
    if problems or dup:
        sys.exit(1)
    with open(out_md, "w", encoding="utf-8", newline="\n") as f:
        f.write(rendered)
    with open(out_tsv, "w", encoding="utf-8", newline="\n") as f:
        f.write("id\tstatus\trepo\tcommit_or_ref\tfile\tline\tanchor_or_quote\tclaim\n")
        for fid in used:
            x = facts[fid]
            f.write("\t".join([
                fid, str(x.get("status") or ""), str(x.get("repo") or ""),
                str(x.get("commit") or x.get("ref") or x.get("source_url") or ""),
                str(x.get("file") or ""), str(x.get("line") or ""),
                str(x.get("anchor") or x.get("quote") or "").replace("\t", " "),
                str(x.get("claim") or "").replace("\t", " ").replace("\n", " "),
            ]) + "\n")
    print(f"written {out_md} and {out_tsv}")


if __name__ == "__main__":
    main()
