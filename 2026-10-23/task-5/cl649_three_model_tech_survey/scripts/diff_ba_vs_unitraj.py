#!/usr/bin/env python3
"""CL649 supplement 01, item 10.2: file-level comparison of the Beyond Accuracy repository
(UniTraj-derived) against the UniTraj commit we use.

Compares git-tracked files of both repositories (working trees at their pinned HEADs).
Text files are compared after normalising line endings; for differing text files the number of
added/removed lines (difflib, relative to our UniTraj) is printed. Binary files by sha256 only.

usage: diff_ba_vs_unitraj.py <out.tsv>
"""
import difflib
import hashlib
import os
import subprocess
import sys

ROOT = r"D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey\repos"
OURS, THEIRS = "UniTraj", "beyond_accuracy"
TEXT_EXT = {".py", ".yaml", ".yml", ".txt", ".md", ".json", ".sh", ".cpp", ".cu", ".h", ".cfg", ".toml", ""}


def tracked(repo):
    out = subprocess.run(["git", "-C", os.path.join(ROOT, repo), "ls-files"],
                         capture_output=True, text=True, check=True).stdout
    return sorted(x for x in out.splitlines() if x)


def head(repo):
    return subprocess.run(["git", "-C", os.path.join(ROOT, repo), "rev-parse", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()


def load(repo, rel):
    with open(os.path.join(ROOT, repo, *rel.split("/")), "rb") as f:
        return f.read()


def main():
    out_path = sys.argv[1]
    ours, theirs = tracked(OURS), tracked(THEIRS)
    so, st = set(ours), set(theirs)
    rows = []
    counts = {"identical": 0, "identical_modulo_eol": 0, "differs": 0, "only_ours": 0, "only_theirs": 0}
    for rel in sorted(so | st):
        if "data_samples/" in rel:
            continue
        if rel in so and rel in st:
            a, b = load(OURS, rel), load(THEIRS, rel)
            if a == b:
                counts["identical"] += 1
                rows.append((rel, "identical", "", ""))
                continue
            ext = os.path.splitext(rel)[1].lower()
            if ext in TEXT_EXT:
                la = a.decode("utf-8", errors="replace").replace("\r\n", "\n").split("\n")
                lb = b.decode("utf-8", errors="replace").replace("\r\n", "\n").split("\n")
                if la == lb:
                    counts["identical_modulo_eol"] += 1
                    rows.append((rel, "identical_modulo_eol", "", ""))
                    continue
                added = removed = 0
                for line in difflib.unified_diff(la, lb, lineterm="", n=0):
                    if line.startswith("+") and not line.startswith("+++"):
                        added += 1
                    elif line.startswith("-") and not line.startswith("---"):
                        removed += 1
                counts["differs"] += 1
                rows.append((rel, "differs", f"+{added}", f"-{removed}"))
            else:
                counts["differs"] += 1
                rows.append((rel, "differs_binary", hashlib.sha256(a).hexdigest()[:12], hashlib.sha256(b).hexdigest()[:12]))
        elif rel in so:
            counts["only_ours"] += 1
            rows.append((rel, "only_in_UniTraj_dea7c744", "", ""))
        else:
            counts["only_theirs"] += 1
            rows.append((rel, "only_in_beyond_accuracy", "", ""))
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# ours {OURS} HEAD {head(OURS)}\n# theirs {THEIRS} HEAD {head(THEIRS)}\n")
        f.write("# data_samples/ excluded; +/- are lines in theirs relative to ours\n")
        f.write("file\tstatus\tc1\tc2\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
        f.write("# " + " ".join(f"{k}={v}" for k, v in counts.items()) + "\n")
    print(" ".join(f"{k}={v}" for k, v in counts.items()))
    for r in rows:
        if r[1] not in ("identical", "identical_modulo_eol"):
            print("\t".join(r))


if __name__ == "__main__":
    main()
