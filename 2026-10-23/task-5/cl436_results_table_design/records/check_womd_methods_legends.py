"""Verify the copy-ready manuscript text and its source mapping without scoring data."""

from pathlib import Path
import re
import sys


DESIGN = Path(__file__).resolve().parents[1]
ROOT = DESIGN.parent
SPEC = ROOT / "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
GATE = ROOT / "GATE_CL436_TABLE_DESIGN_R3.md"
DRAFT = DESIGN / "WOMD_METHODS_AND_TABLE_LEGENDS.md"


def read(path):
    return path.read_text(encoding="utf-8")


def source_row(text, row):
    return next(line for line in text.splitlines() if line.startswith(f"| {row} ·"))


def has(text, phrases):
    return tuple(phrase for phrase in phrases if phrase in text)


def method_pairs(markdown):
    return re.findall(r"^\| G contrast \| ([^|]+) \| (\d+) \| (\d+) \|", markdown, re.M)


def main():
    spec, gate, markdown = (read(path) for path in (SPEC, GATE, DRAFT))
    paper, review = markdown.split("## 审阅备注", maxsplit=1)
    methods, legends = paper.split("## Table legends", maxsplit=1)
    expected_pairs = [("N6−M1", "225", "228"), ("M2−C-eval", "222", "229")]
    changed_mapping = review.replace("| G contrast | M2−C-eval | 222 |", "| G contrast | M2−C-eval | 225 |", 1)
    changed_legends = legends.replace("□", "12.3", 1)

    checks = [
        ("methods comparator roles",
         has(methods, ("same scenes and step sizes", "full predicted residual direction",
                       "retains the recipient's axis", "reapplies the gate", "component-wise median")),
         ("same scenes and step sizes", "full predicted residual direction",
          "retains the recipient's axis", "reapplies the gate", "component-wise median")),
        ("legends paired direction",
         has(legends, ("N6 minus M1", "M2 minus C-eval", "favors the first-named method")),
         ("N6 minus M1", "M2 minus C-eval", "favors the first-named method")),
        ("negative contrast orientation", "N6 minus M1" in legends.replace("N6 minus M1", "M1 minus N6"), False),
        ("source contrast levels",
         tuple(tuple(re.findall(r"A9[58]", source_row(spec, row).split("|")[6])) for row in (225, 222, 228, 229)),
         (("A95",), ("A95",), ("A95", "A98"), ("A95", "A98"))),
        ("primary and companion output mapping", method_pairs(review), expected_pairs),
        ("negative mapping", method_pairs(changed_mapping) == expected_pairs, False),
        ("receipt confirms main and companion rows",
         has(gate, ("A95 主带取 225", "A95 主带取 222", "分别取 228 和 229")),
         ("A95 主带取 225", "A95 主带取 222", "分别取 228 和 229")),
        ("cohort and paired estimator",
         has(methods, ("strictly below zero", "at least two", "within each scene",
                       "equal weight", "20,000", "2,000", "18,000", "0.00625", "0.99375")),
         ("strictly below zero", "at least two", "within each scene",
          "equal weight", "20,000", "2,000", "18,000", "0.00625", "0.99375")),
        ("registered percentile source", "0.00625/0.99375" in spec, True),
        ("negative companion quantile", "0.99375" in methods.replace("0.99375", "0.99"), False),
        ("145 populations and exclusions",
         has(paper, ("full resampling frame", "replaceable-scene count", "finite correlations",
                     "fewer than two matched swap gains", "constant in either prediction set",
                     "four or fewer replaceable scenes")),
         ("full resampling frame", "replaceable-scene count", "finite correlations",
          "fewer than two matched swap gains", "constant in either prediction set",
          "four or fewer replaceable scenes")),
        ("negative 145 display support",
         "four or fewer replaceable scenes" in legends.replace(
             "four or fewer replaceable scenes", "four or fewer final scenes"), False),
        ("candidate caveat outside manuscript", ("addendum_cell" in review, "addendum_cell" in paper), (True, False)),
        ("null and missing distinctions",
         has(legends, ("structural zero", "suppressed", "not estimable",
                       "retains its primary reading", "Unavailable companion")),
         ("structural zero", "suppressed", "not estimable",
          "retains its primary reading", "Unavailable companion")),
        ("existing legend coverage", re.findall(r"^### ([A-I])\.", legends, re.M), list("ABCDEFGHI")),
        ("outcome blank markers", legends.count("□") >= 18, True),
        ("negative outcome cell", changed_legends.count("□") == legends.count("□"), False),
        ("manuscript independent of project identifiers",
         re.findall(r"\bCL\d{3}\b|\[C\d+\]|\brow (?:222|225|228|229)\b", paper), []),
    ]
    failures = 0
    for label, observed, expected in checks:
        status = "MATCH" if observed == expected else "DIFFERENT"
        failures += observed != expected
        print(f"{label}: expected {expected!r} | observed {observed!r} | {status}")
    print(f"checks={len(checks)} differences={failures}")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
