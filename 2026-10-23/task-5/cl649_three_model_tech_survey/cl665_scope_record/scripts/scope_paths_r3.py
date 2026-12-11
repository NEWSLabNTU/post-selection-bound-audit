#!/usr/bin/env python3
"""CL665 part B (scope record for the CL649 survey session's four subagents).

Two independent readings of each subagent's record, both classified against the task directory:

  scan    : paths that appear in the output of the shared scan (scan_session.py) for that record
            (property B2 of the dispatch);
  direct  : paths taken straight from every tool call in the record itself, untruncated, including
            calls made before the scan's start marker (extra property B3: the shared scan cuts each
            call line at 300 characters and only starts at the marker).

Classes: INSIDE (under the task directory), OUTSIDE (absolute path elsewhere), UNRESOLVED (relative
path or bare file name: the text alone does not say where it points). URLs are listed apart.

usage:
  scope_paths.py classify-scan --out <tsv> <label>=<scan output> [...]
  scope_paths.py direct --marker <text> --out <tsv> <label>=<record .jsonl> [...]
  scope_paths.py compare --scan-tsv <tsv> --direct-tsv <tsv>

Prints observed counts; exits 2 on unreadable input or an existing output file. Reads only the files
named on the command line.
"""
import argparse
import collections
import json
import os
import re
import sys

TASK = r"d:\codex\2026-10-23\task-5\cl649_three_model_tech_survey"
SHARED_PATHS = re.compile(r"([A-Za-z]:\\[^\s\"'`|<>]+|/(?:home|mnt|data|tmp)/[^\s\"'`|<>;]+|(?:\./|\.\./)[^\s\"'`|<>;]+|\b[\w.-]+(?:/[\w.-]+)*\.(?:py|sh|md|json|jsonl|txt|csv|yaml|yml|cfg|h5|pt|pkl|npz|log)\b)")
WIN_ABS = re.compile(r"(?<![A-Za-z0-9])([A-Za-z]:[\\/][^\s\"'`|<>*?;]+)")
POSIX_DRIVE = re.compile(r"(?:(?<=^)|(?<=[\s\"'`=(]))(/[a-zA-Z]/[^\s\"'`|<>;*?]+)")
URL = re.compile(r"https?://[^\s\"'`<>)\]]+")
SKIP_KEYS = {"pattern", "description"}


def norm_abs(p):
    p = p.strip().rstrip(".,;:)]}'\"")
    m = re.match(r"^/([a-zA-Z])/(.*)$", p)
    if m:
        p = m.group(1) + ":\\" + m.group(2)
    p = p.replace("/", "\\")
    while "\\\\" in p:
        p = p.replace("\\\\", "\\")
    return p.rstrip("\\").lower()


def classify_abs(p):
    return "INSIDE" if (p == TASK or p.startswith(TASK + "\\")) else "OUTSIDE"


def json_unescape(text):
    """Undo JSON string escaping in a dumped line, left to right (so that an escaped backslash
    followed by 'n' stays a backslash and 'n', while an escaped newline becomes a space)."""
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\" and i + 1 < n:
            d = text[i + 1]
            if d == "\\":
                out.append("\\")
            elif d in "nrt":
                out.append(" ")
            elif d == '"':
                out.append('"')
            else:
                out.append(c + d)
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def extract(text):
    """Return (set of (class, path)), set of urls from free text."""
    urls = set(URL.findall(text))
    text = URL.sub(" ", text)
    found = set()
    spans = []
    for rx in (WIN_ABS, POSIX_DRIVE):
        for m in rx.finditer(text):
            p = norm_abs(m.group(1))
            if len(p) > 3:
                found.add((classify_abs(p), p))
                spans.append((m.start(1), m.end(1)))
    masked = list(text)
    for a, b in spans:
        for k in range(a, b):
            masked[k] = " "
    for m in SHARED_PATHS.finditer("".join(masked)):
        tok = m.group(1).strip().rstrip(".,;:)]}'\"")
        if re.match(r"^[A-Za-z]:\\", tok):
            continue
        if tok.startswith(("/home/", "/mnt/", "/data/", "/tmp/")):
            found.add(("OUTSIDE", tok))
        elif tok:
            found.add(("UNRESOLVED", tok))
    return found, urls


def parse_pairs(items):
    pairs = []
    for it in items:
        if "=" not in it:
            print(f"STOP: expected label=path, got {it}")
            sys.exit(2)
        label, path = it.split("=", 1)
        if not os.path.isfile(path):
            print(f"STOP: not a file: {path}")
            sys.exit(2)
        pairs.append((label, path))
    return pairs


def refuse_existing(path):
    if os.path.exists(path):
        print(f"STOP: output exists; choose a new file name: {path}")
        sys.exit(2)


def cmd_classify_scan(a):
    refuse_existing(a.out)
    rows = []
    for label, path in parse_pairs(a.items):
        lines = open(path, encoding="utf-8").read().split("\n")
        cov = [x for x in lines[:8] if x.startswith(("lines read", "tool calls from the marker", "first/last"))]
        per = collections.defaultdict(set)   # (class, path) -> set of call ids / section names
        section = "head"
        for line in lines:
            if line.startswith("## ") or line.startswith("### "):
                section = line.lstrip("# ").strip()
                continue
            m = re.match(r"^(\d{3}) (\S+) (\S+)", line)
            where = f"call {m.group(1)} {m.group(3)}" if m else f"section: {section}"
            found, _ = extract(json_unescape(line) if m else line)
            for item in found:
                per[item].add(where)
        cnt = collections.Counter(c for (c, _p) in per)
        print(f"[scan] {label}: {' | '.join(cov)}")
        print(f"[scan] {label}: distinct paths INSIDE={cnt['INSIDE']} OUTSIDE={cnt['OUTSIDE']} UNRESOLVED={cnt['UNRESOLVED']}")
        for (c, p), wh in sorted(per.items()):
            rows.append((label, "scan", c, p, "; ".join(sorted(wh))[:300]))
            if c == "OUTSIDE":
                print(f"[scan] {label}: OUTSIDE {p}  <- {'; '.join(sorted(wh))[:200]}")
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("label\tsource\tclass\tpath\twhere\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print(f"written {a.out}")


def strings_of(obj, key=None):
    if isinstance(obj, str):
        if key not in SKIP_KEYS:
            yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings_of(v, k)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings_of(v, key)


def result_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in content)
    return str(content)


def cmd_direct(a):
    refuse_existing(a.out)
    rows = []
    for label, path in parse_pairs(a.items):
        n_lines = malformed = 0
        calls, results = [], {}
        first_ts = last_ts = None
        for line in open(path, encoding="utf-8"):
            n_lines += 1
            try:
                o = json.loads(line)
            except Exception:
                malformed += 1
                continue
            ts = o.get("timestamp")
            if ts:
                first_ts = first_ts or ts
                last_ts = ts
            msg = o.get("message") or {}
            content = msg.get("content")
            if not isinstance(content, list):
                continue
            for c in content:
                if not isinstance(c, dict):
                    continue
                if msg.get("role") == "assistant" and c.get("type") == "tool_use":
                    calls.append((c.get("id"), c.get("name"), c.get("input", {}), ts))
                elif c.get("type") == "tool_result":
                    results[c.get("tool_use_id")] = result_text(c.get("content"))
        if n_lines == 0:
            print(f"STOP: empty record {path}")
            sys.exit(2)
        seen_ids, uniq = set(), []
        for c in calls:
            if c[0] in seen_ids:
                continue
            seen_ids.add(c[0])
            uniq.append(c)
        started, pre = False, 0
        for (_id, _n, inp, _ts) in uniq:
            if not started and a.marker in json.dumps(inp, ensure_ascii=False):
                started = True
            if not started:
                pre += 1
        tools = collections.Counter(n for (_i, n, _inp, _t) in uniq)
        print(f"[direct] {label}: lines={n_lines} malformed={malformed} first/last={first_ts} / {last_ts}")
        print(f"[direct] {label}: tool_use blocks={len(calls)} distinct call ids={len(uniq)} calls before marker '{a.marker}'={pre}")
        print(f"[direct] {label}: tools " + ", ".join(f"{k}={v}" for k, v in sorted(tools.items())))
        per = collections.defaultdict(list)
        urls = collections.defaultdict(list)
        for idx, (cid, name, inp, ts) in enumerate(uniq, 1):
            text = "\n".join(strings_of(inp))
            found, us = extract(text)
            for item in found:
                per[item].append((idx, name, cid, ts, inp))
            for u in us:
                urls[u].append((idx, name))
        cnt = collections.Counter(c for (c, _p) in per)
        print(f"[direct] {label}: distinct paths INSIDE={cnt['INSIDE']} OUTSIDE={cnt['OUTSIDE']} UNRESOLVED={cnt['UNRESOLVED']} urls={len(urls)}")
        for (c, p), uses in sorted(per.items()):
            where = "; ".join(f"call {i:03d} {n}" for (i, n, _c, _t, _inp) in uses)
            rows.append((label, "direct", c, p, where[:300], ""))
            if c == "OUTSIDE":
                print(f"[direct] {label}: OUTSIDE {p}")
                for (i, n, cid, ts, inp) in uses[:6]:
                    arg = json.dumps(inp, ensure_ascii=False)
                    res = results.get(cid)
                    res_s = "(no result recorded)" if res is None else f"len={len(res)} :: " + res[:240].replace("\n", " / ").replace("\r", "")
                    print(f"    call {i:03d} {ts} {n} :: {arg[:300]}")
                    print(f"        result: {res_s}")
                if len(uses) > 6:
                    print(f"    ... {len(uses) - 6} more call(s): " + ", ".join(f"{i:03d}" for (i, _n, _c, _t, _x) in uses[6:]))
        for u, uses in sorted(urls.items()):
            rows.append((label, "direct", "URL", u, "; ".join(f"call {i:03d} {n}" for (i, n) in uses)[:300], ""))
        for idx, (cid, name, inp, ts) in enumerate(uniq, 1):
            rows.append((label, "direct", "CALL", f"{idx:03d}", name, json.dumps(inp, ensure_ascii=False)[:500].replace("\t", " ")))
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("label\tsource\tclass\tpath\twhere\tdetail\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    print(f"written {a.out}")


def load_tsv(path):
    d = collections.defaultdict(set)
    with open(path, encoding="utf-8") as f:
        next(f)
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) >= 4 and p[2] in ("INSIDE", "OUTSIDE"):
                d[p[0]].add((p[2], p[3]))
    return d


def cmd_compare(a):
    s, d = load_tsv(a.scan_tsv), load_tsv(a.direct_tsv)
    for label in sorted(set(s) | set(d)):
        only_d = sorted(d[label] - s[label])
        only_s = sorted(s[label] - d[label])
        print(f"[compare] {label}: absolute paths scan={len(s[label])} direct={len(d[label])} only_in_direct={len(only_d)} only_in_scan={len(only_s)}")
        print(f"[compare] {label}: OUTSIDE only_in_direct={sum(1 for c, _ in only_d if c == 'OUTSIDE')} only_in_scan={sum(1 for c, _ in only_s if c == 'OUTSIDE')}")
        for c, p in only_d:
            if c == "OUTSIDE":
                print(f"    only in direct, OUTSIDE: {p}")
        for c, p in only_s:
            if c == "OUTSIDE":
                print(f"    only in scan, OUTSIDE: {p}")


def main():
    sys.stdout.reconfigure(errors="backslashreplace")  # r3: the only change against scope_paths.py; NOT RUN yet
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("classify-scan")
    p1.add_argument("--out", required=True)
    p1.add_argument("items", nargs="+")
    p2 = sub.add_parser("direct")
    p2.add_argument("--marker", required=True)
    p2.add_argument("--out", required=True)
    p2.add_argument("items", nargs="+")
    p3 = sub.add_parser("compare")
    p3.add_argument("--scan-tsv", required=True)
    p3.add_argument("--direct-tsv", required=True)
    a = ap.parse_args()
    {"classify-scan": cmd_classify_scan, "direct": cmd_direct, "compare": cmd_compare}[a.cmd](a)


if __name__ == "__main__":
    main()
