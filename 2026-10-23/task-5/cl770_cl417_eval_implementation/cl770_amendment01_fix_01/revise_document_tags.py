"""Retain first gate receipts and attach missing sentence-level source tags."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def copy(source, destination, replacements):
    text = (ROOT / source).read_text(encoding="utf-8")
    text = re.sub(r"^Written .*$", "Written {{NOW}}", text, count=1, flags=re.M)
    for before, after in replacements:
        assert text.count(before) == 1, before
        text = text.replace(before, after, 1)
    with (ROOT / destination).open("x", encoding="utf-8", newline="\n") as output:
        output.write(text)


def main():
    copy("DESIGN_FIX01_DELTA_DRAFT.md", "DESIGN_FIX01_DELTA_DRAFT_r2.md", [
        ("Public scientific output before terminal disclosure is only the verified append bit;",
         "Public scientific output before terminal disclosure is only the verified append bit[C16][C20][C30];")])
    copy("EVIDENCE_FIX01_DELTA_DRAFT.md", "EVIDENCE_FIX01_DELTA_DRAFT_r2.md", [
        ("final03 passes unchanged tests and expected values.",
         "final03 passes unchanged tests and expected values[C11][C12][C19].")])
    copy("REPORT_FIX01.md", "REPORT_FIX01_r2.md", [
        ("(DESIGN_FIX01_DELTA_DRAFT.md)", "(DESIGN_FIX01_DELTA_DRAFT_r2.md)"),
        ("(EVIDENCE_FIX01_DELTA_DRAFT.md)", "(EVIDENCE_FIX01_DELTA_DRAFT_r2.md)"),
        ("## 已读角色与以后待绑定", "文档首检指出 DESIGN 与 EVIDENCE 各一句缺逐句引证；r2 在原句补原来源标签，首稿及 REFUSE 回执保留，科学内容和行为验收未改。[C11][C12][N01]\n\n## 已读角色与以后待绑定")])


if __name__ == "__main__":
    main()
