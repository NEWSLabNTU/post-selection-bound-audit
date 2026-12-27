# -*- coding: utf-8 -*-
"""Overview of one saved paper so that a reader knows which lines to read. usage: digest.py KEY [KEY ...]
Prints: first part of the text (title, abstract), the headings with line numbers, every table with its rows joined, figure captions, and lines that name one of the two sides. Line numbers are those of the saved file."""
import os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIDE = re.compile(r"\bw/o\b|without|ablat|frozen|freez|retrain|fine-?tun|post-?process|post-?hoc|refine(?:ment|r)|residual|correct(?:ion|or)|re-?rank|select(?:ion|or|ing)|prun|filter|mask(?:ed|ing)|remov|project(?:ion|ed) (?:on|in)to|guidance|test-time|inference[- ]time|early fusion|late fusion|calibrat|conformal|ensembl|copy|retriev", re.I)
def show(key):
    d = os.path.join(H, "fulltext", key); f = next((x for x in ("text.txt", "html.txt", "page.txt") if os.path.exists(os.path.join(d, x)) and os.path.getsize(os.path.join(d, x)) > 6000), None)
    if not f: print("=" * 20, key, "no body saved"); return
    L = open(os.path.join(d, f), encoding="utf-8").read().split("\n"); n = len(L); end = next((i for i in range(n - 1, n // 3, -1) if re.match(r"^\W*(\d+\W*)?(references|bibliography|literature cited)\W*$", L[i].strip(), re.I)), n)
    print("=" * 20, key, "file=fulltext/%s/%s" % (key, f), "lines=%d" % n, "references from line %d" % (end + 1))
    o, c = [], 0
    for i, l in enumerate(L):
        l = l.strip()
        if not l: continue
        o.append(l); c += len(l)
        if c > 2600: break
    print("[start, lines 1-%d] " % (i + 1) + " ".join(o))
    hd = [(i + 1, l.strip()) for i, l in enumerate(L[:end]) if re.match(r"^\s*(#+ |\d{1,2}(\.\d{1,2}){0,2}\.?\s+[A-Z]|[IVX]{1,4}\.\s+[A-Z]|[A-H]\.\s+[A-Z])", l) and 4 < len(l.strip()) < 80]
    print("[headings] " + " ; ".join("%d:%s" % h for h in hd[:70]))
    T = [i for i, l in enumerate(L) if re.match(r"^\s*(\|\s*)?(table|tab\.)\s*[\dIVXA-Z]+[.:\s]", l, re.I) and (re.match(r"^\s*(\|\s*)?(table|tab\.)\s*[\dIVXA-Z.]+\s*([.:|]|$|[A-Z])", l, re.I))]
    for i in T[:16]:
        a = max(0, i - 4); s = " ".join(x.strip() for x in L[i:i + 75] if x.strip())
        print("[TABLE lines %d-%d] %s" % (i + 1, min(n, i + 75), s[:750]))
        if i in T[:16] and i > 40: print("    [before it, lines %d-%d] %s" % (max(1, i - 45), i, " ".join(x.strip() for x in L[max(0, i - 46):i] if x.strip())[-420:]))
    F = [i for i, l in enumerate(L) if re.match(r"^\s*fig(ure|\.)\s*\d+\s*[.:]", l, re.I)]
    for i in F[:12]: print("[FIG line %d] %s" % (i + 1, " ".join(x.strip() for x in L[i:i + 3])[:230]))
    k, last = 0, -9
    for i, l in enumerate(L[:end]):
        if i > 45 and i - last > 3 and SIDE.search(l):
            print("[%d] %s" % (i + 1, " ".join(x.strip() for x in L[max(0, i - 1):i + 2])[:210])); k += 1; last = i
            if k >= 42: print("[more lines not shown]"); break
for k in sys.argv[1:]: show(k)
