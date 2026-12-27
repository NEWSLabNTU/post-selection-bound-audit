# -*- coding: utf-8 -*-
"""Ruling 01, section 3, item 2: what differs between the refused report and the new one. Sections 1 to 7 and both appendices must be the same byte for byte;
in the claims block only the five line numbers, the kind of the 23 N notes, refreshed digests of my own scan and new claims may differ.
Usage: compare_regate.py [--break]   --break = wrong copy: one number in a card changed in the new report, must FAIL. Prints every changed line."""
import difflib, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); a = open(H + "/records/report_before_gate_2.md", encoding="utf-8").read(); b = open(H + "/REPORT_NOVELTY_DEEP_SUPP01_20261223.md", encoding="utf-8").read(); bad = 0
if "--break" in sys.argv: assert b.count("0.4187/0.4122") == 1; b = b.replace("0.4187/0.4122", "0.4187/0.4123")
def parts(s):
    t, c = s.split("```claims\n"); p = re.split(r"\n(?=## )", t); return {x.split("\n")[0]: x for x in p[1:]}, p[0], c
(pa, ha, ca), (pb, hb, cb) = parts(a), parts(b); free = [k for k in pb if k[3] in "八九"]
for k in list(dict.fromkeys(list(pa) + list(pb))):
    same = pa.get(k) == pb.get(k); bad += (not same) and k not in free; print(("same     " if same else "changed  ") + k)
x = re.sub(r"写于 [^，]*，", "写于 T，", hb); y = re.sub(r"写于 [^，]*，", "写于 T，", ha); print("same      head, apart from the time" if x == y else "changed  head"); bad += x != y
A, B = [{l.split(" | ")[0]: l for l in c.replace("```", "").strip().split("\n")} for c in (ca, cb)]; kinds = {}
for k in A:
    if k not in B: bad += 1; print("claim lost", k); continue
    if A[k] == B[k]: continue
    f, g = A[k].split(" | "), B[k].split(" | ")
    if f[1] == g[1] == "line" and f[2] == g[2] and f[4] == g[4]: why = "line number only"
    elif f[1] == "nonvalue" and g[1] == "nocode" and set(f[2].split(", ")) == set(g[2].split("：")[-1].split(", ")): why = "kind of note only"
    elif k == "C13" and f[:3] == g[:3]: why = "digest of my refreshed command scan"
    else: why = "OTHER"; bad += 1
    kinds.setdefault(why, []).append(k)
print("claims changed:", kinds); print("claims added:", [k for k in B if k not in A]); bad += len(kinds.get("line number only", [])) != 5 or len(kinds.get("kind of note only", [])) != 23
print("\n--- changed lines"); [print(l[:400]) for l in difflib.unified_diff(a.split("\n"), b.split("\n"), "refused", "new", lineterm="", n=0)]
print("RESULT compare:", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
