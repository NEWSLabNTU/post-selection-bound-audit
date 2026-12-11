"""Render sourced cells from verified current rows, with one reference per populated cell."""
import html
from collections import defaultdict

from build_register import OUT as cli_output_root, ROOT, SUMMARY, cli, evaluate, group, quantity
from validate_register import compare


def display(text):
    return html.escape(text, quote=False).replace("\\", "\\\\").replace("|", "&#124;").replace("\r\n", "<br>").replace("\r", "<br>").replace("\n", "<br>")


def mdrow(cells):
    return "| " + " | ".join(display(c) for c in cells) + " |"


def render(rows, lang, key):
    groups = defaultdict(dict)
    for r in rows:
        key_fields = (quantity(r), r["quantity_plain_zh"], r["quantity_plain_en"], r["unit"])
        groups[key_fields][r["seed"]] = r
    seeds = {r["seed"] for r in rows}
    regular = seeds.difference(SUMMARY)
    columns = sorted(regular, key=lambda s: (0, int(s), s) if s.isdecimal() else (1, 0, s))
    columns += [s for s in SUMMARY if s in seeds]
    english = lang == "en"
    headings = [(("Summary " if english else "汇总 ") if s in SUMMARY else ("Seed " if english else "种子 ")) + s for s in columns]
    lines = ["# " + " / ".join(key), "", mdrow(["Quantity" if english else "量", *headings]), mdrow(["---"] * (1 + len(columns)))]
    refs = []
    for _, by_seed in sorted(groups.items()):
        r = next(iter(by_seed.values()))
        label = r["quantity_plain_" + lang]
        if r["quantity_symbol"] not in ("", "-"):
            label += " (" + r["quantity_symbol"] + ")"
        if r["unit"] not in ("", "-"):
            label += " [" + r["unit"] + "]"
        cells = []
        for s, heading in zip(columns, headings):
            if s in by_seed:
                row = by_seed[s]
                cells.append(row["value_text"])
                refs.append(f"- {display(label)} · {display(heading)} · {display(row['row_id'])}")
            else:
                cells.append("—")
        lines.append(mdrow([label, *cells]))
    lines += ["", "## Cell sources" if english else "## 单元格来源", "", *refs]
    return "\n".join(lines) + "\n"


def make(root, output):
    rows, _, _, _ = evaluate(root)
    discrepancies = compare(output / "RESULTS_REGISTER.csv", rows)
    if discrepancies:
        raise ValueError("\n".join(discrepancies))
    groups = defaultdict(list)
    for row in rows:
        if row["status"] == "current" and row["row_check"] == "PASS":
            groups[group(row)].append(row)
    directory = output / ("tables_r2" if output == cli_output_root else "tables")
    directory.mkdir(exist_ok=False)
    for key, group_rows in sorted(groups.items()):
        for lang in ("zh", "en"):
            with (directory / ("_".join((*key, lang)) + ".md")).open("x", encoding="utf-8") as f:
                f.write(render(group_rows, lang, key))
    return len(groups) * 2


if __name__ == "__main__":
    print(f"tables={make(ROOT, cli(__doc__))}")

