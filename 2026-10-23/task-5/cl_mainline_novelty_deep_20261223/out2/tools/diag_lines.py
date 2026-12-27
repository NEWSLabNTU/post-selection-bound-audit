"""Read-only: for every line claim on out2/fulltext in the refused report, where the value stands when lines are counted by newline only and by str.splitlines()."""
import os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s = open(H + "/REPORT_NOVELTY_DEEP_SUPP01_20261223.md", encoding="utf-8").read()
for m in re.finditer(r'^(C\d+) \| line \| (T5\\\S*fulltext\\(\S+?)\\text\.txt) \| (\d+) \| contains "([^"]+)"', s, re.M):
    c, _, k, n, v = m.groups(); n = int(n); t = open(H + "/fulltext/" + k + "/text.txt", encoding="utf-8", errors="replace", newline="").read()
    a = t.replace("\r\n", "\n").split("\n"); b = t.splitlines(); d = [ch for ch in ("\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029") if ch in t]
    near = [i + 1 for i, x in enumerate(a) if v in x]; nearb = [i + 1 for i, x in enumerate(b) if v in x]
    print(c, k, "claimed", n, v, "| newline count: hit", n <= len(a) and v in a[n - 1], near[:6], "| splitlines: hit", n <= len(b) and v in b[n - 1], nearb[:6], "| other breaks", {repr(x): t.count(x) for x in d})
