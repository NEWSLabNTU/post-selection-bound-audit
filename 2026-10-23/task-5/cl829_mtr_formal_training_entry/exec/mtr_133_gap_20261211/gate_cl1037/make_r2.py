# draft r2 and builder r2: the two program digests get their own sha claims (gate refused r1 for that); one supersedes sentence. Nothing else changes.
from pathlib import Path
G = Path(__file__).resolve().parent
def edit(a, b, subs):
    t = (G / a).read_text(encoding="utf-8")
    for x, y in subs: assert t.count(x) == 1, x; t = t.replace(x, y)
    (G / b).open("x", encoding="utf-8", newline="\n").write(t); print("WROTE", b)
edit("REPORT_DRAFT_r1.md", "REPORT_DRAFT_r2.md", [("3b69749a89\n", "3b69749a89 [C51]\n"), ("63b5257d18\n", "63b5257d18 [C52]\n"), ("139 的时钟比本机慢约 3.5 分钟 [N01]。", "139 的时钟比本机慢约 3.5 分钟。本件取代同目录未带 r2 的那一稿：门禁拒绝了它，因为两行程序摘要缺标签，内容没有变 [N01]。")])
edit("finish_report_r1.py", "finish_report_r2.py", [("tags = set(re.findall(", 'sha("C51", G + r"\\reg_s35\\noise_reg.py", "4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89"); sha("C52", G + r"\\curves_s28\\noise_curve.py", "589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18")\ntags = set(re.findall('),])
