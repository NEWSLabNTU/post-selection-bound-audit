# -*- coding: utf-8 -*-
"""Ruling 01, section 3, items 1-3. Read-only on the archives. For every line claim of the refused report (records/report_before_gate_2.md):
new line = old line - number of lone carriage returns before the start of the old line (old line counted with LF, CRLF and lone CR as breaks).
No search. FAIL when the quoted value is not on the new line (LF count, as the gate counts). Digests of the cited files before and after.
Usage: renumber.py [--break]   --break = wrong copy: one lone CR more is subtracted, must FAIL.  -> records/renumber.json (not with --break)"""
import hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T5 = os.path.dirname(os.path.dirname(H)); BR = "--break" in sys.argv
s = open(H + "/records/report_before_gate_2.md", encoding="utf-8").read(); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); out, bad, before = [], 0, {}
for m in re.finditer(r'^(C\d+) \| line \| T5\\(\S+) \| (\d+) \| contains "([^"]+)"', s, re.M):
    c, rel, old, v = m.group(1), m.group(2), int(m.group(3)), m.group(4); p = T5 + "/" + rel.replace("\\", "/"); before.setdefault(p, sha(p))
    raw = open(p, "rb").read().decode("utf-8", "replace"); brk = [x for x in re.finditer(r"\r\n|\n|\r", raw)]; upto = brk[:old - 1]
    cr = sum(x.group() == "\r" for x in upto); tot = sum(x.group() == "\r" for x in brk); new = old - cr - (1 if BR and cr else 0)
    line = raw.replace("\r\n", "\n").split("\n")[new - 1]; ok = v in line; bad += not ok
    out.append({"claim": c, "file": rel, "value": v, "old": old, "lone_cr_before": cr, "lone_cr_in_file": tot, "new": new, "ok": ok})
    print("%s %s | old %d | lone CR before %d of %d | new %d | value %s | %s | line: %r" % (c, rel.replace("cl_mainline_novelty_deep_20261223\\out2\\", ""), old, cr, tot, new, v, "OK" if ok else "NOT ON THE LINE", line.replace("\r", "<CR>")[:120]))
after = {p: sha(p) for p in before}; same = after == before
print("claims", len(out), "| line number changed", sum(o["new"] != o["old"] for o in out), "| files with a lone CR", sum(o["lone_cr_in_file"] > 0 for o in out)); print("cited files unchanged", same, len(before))
for p in sorted(before): print("  ", before[p], after[p] == before[p], os.path.relpath(p, T5).replace("\\", "/"))
if not BR: json.dump({"rows": out, "sha": {os.path.relpath(p, T5).replace("\\", "/"): h for p, h in before.items()}}, open(H + "/records/renumber.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("RESULT renumber:", "PASS" if not bad and same else "FAIL"); sys.exit(0 if not bad and same else 1)
