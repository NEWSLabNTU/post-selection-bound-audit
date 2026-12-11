import csv
from pathlib import Path

record = Path(__file__).resolve().parent
out = record.parents[1]
matched = unmatched = 0
with (out / "LEDGER_LINKS.csv").open(encoding="utf-8-sig", newline="") as stream:
    for row in csv.DictReader(stream):
        if row["匹配的文件"]:
            matched += 1
        else:
            unmatched += 1

log = dict(line.split("=", 1) for line in (record / "RUN_LOG.txt").read_text(encoding="utf-8").splitlines() if "=" in line)
total = matched + unmatched
print(f"total={total}\nmatched={matched}\nunmatched={unmatched}\nbuild_rows={log['rows.LEDGER_LINKS']}")
if total != int(log["rows.LEDGER_LINKS"]):
    raise ValueError("The published CSV row count differs from the rebuild log")

