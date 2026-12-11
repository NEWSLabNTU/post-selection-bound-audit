#!/usr/bin/env python3
"""CL649: resolve fact anchors to line numbers.

Each fact names a repo (folder under repos\\), a repo-relative file and the exact text of one
line (whitespace-stripped). This script opens the file at the pinned commit (working tree, or
`git show <ref>:<file>` when the fact carries "ref"), finds the lines whose stripped text equals
the anchor, takes the requested occurrence, and writes the line number.

No line number in the report is typed by hand; they all come from the output of this script.
An anchor that is not found verbatim is reported as NOT_FOUND and the run exits non-zero.

usage: resolve_anchors.py <facts.json> <out.tsv> <out.json>
"""
import json
import os
import subprocess
import sys

ROOT = r"D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey"
REPOS = os.path.join(ROOT, "repos")


def head_of(repo):
    return subprocess.run(["git", "-C", os.path.join(REPOS, repo), "rev-parse", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()


def read_lines(repo, rel, ref):
    if ref:
        out = subprocess.run(["git", "-C", os.path.join(REPOS, repo), "show", f"{ref}:{rel}"],
                             capture_output=True, check=True).stdout
        text = out.decode("utf-8", errors="replace")
        commit = subprocess.run(["git", "-C", os.path.join(REPOS, repo), "rev-parse", ref],
                                capture_output=True, text=True, check=True).stdout.strip()
    else:
        path = os.path.join(REPOS, repo, *rel.split("/"))
        with open(path, "rb") as f:
            text = f.read().decode("utf-8", errors="replace")
        commit = head_of(repo)
    return text.splitlines(), commit


def main():
    facts_path, out_tsv, out_json = sys.argv[1:4]
    with open(facts_path, "r", encoding="utf-8-sig") as f:
        facts = json.load(f)
    rows, resolved = [], []
    n_code = n_found = n_missing = n_ambiguous = n_noncode = 0
    seen_ids = set()
    for fact in facts:
        fid = fact.get("id", "?")
        if fid in seen_ids:
            rows.append((fid, "DUPLICATE_ID", "", "", "", ""))
            n_missing += 1
        seen_ids.add(fid)
        repo, rel, anchor = fact.get("repo"), fact.get("file"), fact.get("anchor")
        out = dict(fact)
        if not (repo and rel and anchor):
            n_noncode += 1
            out["line"] = None
            resolved.append(out)
            rows.append((fid, "NO_CODE_ANCHOR", "", "", "", fact.get("source_url") or ""))
            continue
        n_code += 1
        try:
            lines, commit = read_lines(repo, rel, fact.get("ref"))
        except Exception as e:  # file or ref missing
            n_missing += 1
            out["line"] = None
            out["resolve_status"] = "FILE_ERROR"
            resolved.append(out)
            rows.append((fid, "FILE_ERROR", repo, rel, "", repr(e)[:120]))
            continue
        want = anchor.strip()
        hits = [i + 1 for i, line in enumerate(lines) if line.strip() == want]
        occ = int(fact.get("occurrence") or 1)
        if not hits or occ > len(hits):
            n_missing += 1
            out["line"] = None
            out["resolve_status"] = "NOT_FOUND"
            resolved.append(out)
            rows.append((fid, "NOT_FOUND", repo, rel, "", f"hits={len(hits)} occurrence={occ} anchor={want[:80]}"))
            continue
        status = "FOUND"
        if len(hits) > 1 and "occurrence" not in fact:
            status = "FOUND_AMBIGUOUS_TOOK_FIRST"
            n_ambiguous += 1
        n_found += 1
        out["line"] = hits[occ - 1]
        out["commit"] = commit
        out["all_hits"] = hits
        out["resolve_status"] = status
        resolved.append(out)
        rows.append((fid, status, repo, rel, str(hits[occ - 1]), f"commit={commit[:12]} hits={hits}"))
    with open(out_tsv, "w", encoding="utf-8", newline="\n") as f:
        f.write("id\tstatus\trepo\tfile\tline\tdetail\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
        f.write(f"# facts={len(facts)} code_anchors={n_code} found={n_found} "
                f"not_found_or_error={n_missing} ambiguous_took_first={n_ambiguous} non_code={n_noncode}\n")
    with open(out_json, "w", encoding="utf-8", newline="\n") as f:
        json.dump(resolved, f, ensure_ascii=False, indent=1)
    print(f"facts={len(facts)} code_anchors={n_code} found={n_found} (expected {n_code}) "
          f"not_found_or_error={n_missing} (expected 0) ambiguous_took_first={n_ambiguous} non_code={n_noncode}")
    for r in rows:
        if r[1] not in ("FOUND", "NO_CODE_ANCHOR"):
            print("  ", "\t".join(r))
    sys.exit(1 if n_missing else 0)


if __name__ == "__main__":
    main()
