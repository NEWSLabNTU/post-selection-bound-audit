"""draft r3 = r2 with the two full ledger digests moved to M0_CERTIFICATE_DIGESTS_20261213.tsv (the gate refuses unbound 64-hex digests in prose), and that fact stated.
The tsv is read out of the two stored readings, nothing is typed."""
import re
from pathlib import Path
d = Path(__file__).resolve().parent; I = d.parent; G = I.parent / "mtr_133_gap_20261211" / "records"; t = (d / "M0_DRAFT_r2.md").read_text(encoding="utf-8")
def sub(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
rows = []
for l in (G / "ssh241_s06_join_verify.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"([0-9a-f]{64})  (/home/\S+/certificate)/(\S+)$", l)
    if m: rows.append(("06", "241", m.group(2), m.group(3), m.group(1), "ssh241_s06_join_verify.txt"))
cur = None
for l in (I / "records" / "ssh139_01_m0.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("CERT_DIR "): cur = l.split()[1]
    m = re.match(r"  SHA (\S+) ([0-9a-f]{64}) lines", l)
    if m and cur and cur.endswith("womd07_139_20261210/production/certificate"): rows.append(("07", "139", cur, m.group(1), m.group(2), "ssh139_01_m0.txt"))
assert [r[0] for r in rows].count("06") == 6 and [r[0] for r in rows].count("07") == 4, rows
with open(I / "M0_CERTIFICATE_DIGESTS_20261213.tsv", "x", encoding="utf-8", newline="\n") as f: f.write("seed\thost\tfolder\tfile\tsha256\trecord\n" + "".join("\t".join(r) + "\n" for r in rows))
dig = {r[0]: r[4] for r in rows if r[3] == "LEDGER.jsonl"}
sub(dig["06"], dig["06"][:8]); sub(dig["07"], dig["07"][:8]); sub("| LEDGER.jsonl 的 SHA-256 |", "| LEDGER.jsonl 的 SHA-256 前 8 位 |")
sub("08 的 A 部预计", "06、07 两套各文件的完整摘要在 `M0_CERTIFICATE_DIGESTS_20261213.tsv` [C49]。\n\n08 的 A 部预计")
sub("结束时刻都是外推 [N01]。\n", "结束时刻都是外推 [N01]。\n本件取代同目录不带 r2 的一稿：提交门因第 48、49 行两个完整摘要没有绑定而拒绝，回执保留。改动是这两行改写成前 8 位，加上附件那一行和本行；内容与数没有变 [N01]。\n")
with open(d / "M0_DRAFT_r3.md", "x", encoding="utf-8", newline="\n") as f: f.write(t)
s = (d / "finish_m0_r1.py").read_text(encoding="utf-8"); a = "# every time range of table 1 is in the TSV"; assert s.count(a) == 1
s = s.replace(a, 'sha("C49", I + r"\\M0_CERTIFICATE_DIGESTS_20261213.tsv")\n' + a)
with open(d / "finish_m0_r2.py", "x", encoding="utf-8", newline="\n") as f: f.write(s)
