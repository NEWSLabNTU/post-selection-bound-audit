"""Add the sentence-level citations identified by commit_gate v5."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def revise(name, replacements):
    original = ROOT / (name + ".md")
    text = re.sub(r"^Written .*$", "Written {{NOW}}", original.read_text(encoding="utf-8"), count=1, flags=re.M)
    for old, new in replacements:
        assert text.count(old) == 1
        text = text.replace(old, new)
    with (ROOT / (name + "_r2.md")).open("x", encoding="utf-8", newline="\n") as output:
        output.write(text)


def main():
    revise("EVIDENCE_FIX02_DELTA_DRAFT", [
        ("all required dispositions as covered.", "all required dispositions as covered.[C08]"),
        ("a consistent native second M_X F3 failure.", "a consistent native second M_X F3 failure.[C14][C15][C20]"),
        ("expectation is unavailable.", "expectation is unavailable.[C01][C03][C20]"),
        ("only changed implementation modules.", "only changed implementation modules.[C09][C10][C27]"),
    ])
    revise("REPORT_FIX02", [
        ("(EVIDENCE_FIX02_DELTA_DRAFT.md)", "(EVIDENCE_FIX02_DELTA_DRAFT_r2.md)"),
        ("交付实件见", "EVIDENCE 首轮文档检查指出三处逐句引证缺失。修订稿为原句补上原件引用，首稿与拒绝回执保留。[C17][C20][N01]\n\n交付实件见"),
    ])


if __name__ == "__main__":
    main()
