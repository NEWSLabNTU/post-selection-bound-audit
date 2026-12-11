#!/usr/bin/env python3
"""CL654 reviewer check of REPORT_CL649_SOURCES.tsv (independent of the executor's resolve_anchors.py).
For each code row: read <file> at the row's commit with `git show`, compare the stripped text of the cited
line with the anchor; count how many lines of the file equal the anchor; check the commit is reachable.
For paper rows: count whitespace-normalised occurrences of the quote in refs/ba_pdftotext_layout.txt.
Web rows are listed as NOT_CHECKED_HERE.  Read-only.  usage: check_sources_cl654.py <out.tsv>"""
import csv, os, re, subprocess, sys, collections
T5 = os.path.expanduser("~/mnt/task-5")
ROOT = os.path.join(T5, "cl649_three_model_tech_survey")
rows = list(csv.reader(open(os.path.join(ROOT, "REPORT_CL649_SOURCES.tsv"), encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE))
hdr, rows = rows[0], rows[1:]
paper = open(os.path.join(ROOT, "refs", "ba_pdftotext_layout.txt"), encoding="utf-8", errors="replace").read()
norm = lambda s: re.sub(r"\s+", " ", s).strip()
paper_n = norm(paper)
cache = {}
def show(repo, commit, rel):
    k = (repo, commit, rel)
    if k not in cache:
        p = subprocess.run(["git", "-C", os.path.join(ROOT, "repos", repo), "show", f"{commit}:{rel}"], capture_output=True)
        cache[k] = p.stdout.decode("utf-8", errors="replace").splitlines() if p.returncode == 0 else None
    return cache[k]
out, cnt, ids = [], collections.Counter(), collections.Counter()
for r in rows:
    fid, status, repo, commit, rel, line, anchor, claim = r
    ids[fid] += 1
    if repo:
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            res, det = "BAD_COMMIT", commit
        else:
            L = show(repo, commit, rel)
            if L is None: res, det = "FILE_ERROR", ""
            else:
                n = int(line); got = L[n-1].strip() if 0 < n <= len(L) else None
                hits = [i+1 for i, x in enumerate(L) if x.strip() == anchor.strip()]
                if got == anchor.strip():
                    res = "MATCH" if len(hits) == 1 else "MATCH_MULTI"
                    det = "" if len(hits) == 1 else "hits=" + ",".join(map(str, hits))
                else: res, det = "MISMATCH", f"at_line={got!r} hits={hits}"
    elif rel.startswith("refs/"):
        c = paper_n.count(norm(anchor)) if anchor else 0
        res, det = ("PAPER_FOUND" if c >= 1 else ("PAPER_EMPTY_QUOTE" if not anchor else "PAPER_NOT_FOUND")), f"count={c}"
    elif commit.startswith("http"):
        res, det = "WEB_NOT_CHECKED_HERE", commit
    else: res, det = "UNCLASSIFIED", ""
    cnt[res] += 1; out.append((fid, status, repo, rel, line, res, det))
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    f.write("id\tstatus\trepo\tfile\tline\tresult\tdetail\n")
    for o in out: f.write("\t".join(o) + "\n")
print("rows", len(rows), "distinct_ids", len(ids), "dup_ids", [k for k, v in ids.items() if v > 1])
for k, v in sorted(cnt.items()): print(k, v)
for o in out:
    if o[5] not in ("MATCH", "PAPER_FOUND"): print("\t".join(o))
