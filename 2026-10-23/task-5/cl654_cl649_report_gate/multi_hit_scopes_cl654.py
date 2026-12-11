#!/usr/bin/env python3
"""CL654: for every MATCH_MULTI row of CHECK_SOURCES_RUN1.tsv print, for each hit line, the nearest preceding
def/class/cdef/function header, marking the cited one. Read-only. usage: multi_hit_scopes_cl654.py"""
import csv, os, re, subprocess
T5 = os.path.expanduser("~/mnt/task-5"); ROOT = os.path.join(T5, "cl649_three_model_tech_survey")
src = {r[0]: r for r in csv.reader(open(os.path.join(ROOT, "REPORT_CL649_SOURCES.tsv"), encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE)}
hdr = re.compile(r"^\s*(def |class |cdef |cpdef |async def |[A-Za-z_][\w \*]*\(.*\)\s*\{|__global__|void |int |float )")
for r in csv.reader(open("CHECK_SOURCES_RUN1.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
    if len(r) < 7 or r[5] != "MATCH_MULTI": continue
    fid = r[0]; s = src[fid]; repo, commit, rel, line = s[2], s[3], s[4], int(s[5])
    L = subprocess.run(["git", "-C", os.path.join(ROOT, "repos", repo), "show", f"{commit}:{rel}"], capture_output=True).stdout.decode("utf-8", "replace").splitlines()
    out = []
    for h in map(int, r[6].replace("hits=", "").split(",")):
        scope = "<top>"
        for i in range(h - 1, -1, -1):
            if hdr.match(L[i]) and (len(L[i]) - len(L[i].lstrip())) < (len(L[h-1]) - len(L[h-1].lstrip())) or (i < h-1 and re.match(r"^(def |class |cdef |cpdef )", L[i])):
                scope = L[i].strip()[:60]; break
        out.append(("*" if h == line else " ") + f"{h}:{scope}")
    print(fid, os.path.basename(rel), " | ".join(out))
