"""draft r2 = r1 with two sentences made exact (where I looked; what the merge needs)."""
from pathlib import Path
d = Path(__file__).resolve().parent; t = (d / "M0_DRAFT_r1.md").read_text(encoding="utf-8")
def sub(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
sub("我查过的派发与把关里，没有找到把这两闸缩成 32 窗的裁定。", "我按“零幅”等词查过 cl1017、cl1018、cl1020、cl1023、cl1037、cl1067 几个目录，没有找到把这两闸缩成 32 窗的裁定。")
sub("之后自动合并、读回，不用卡。", "之后服务器上的脚本自动合并、读回，不用卡 [N01]。")
with open(d / "M0_DRAFT_r2.md", "x", encoding="utf-8", newline="\n") as f: f.write(t)
