"""Independently reopen current inputs and compare against every register field."""
import csv
import sys

from build_register import COLUMNS, ROOT, cli, evaluate


def compare(path, rows):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != COLUMNS:
            return ["register header differs"]
        saved = list(reader)
    failures = []
    if len(saved) != len(rows):
        failures.append(f"row count expected={len(rows)} observed={len(saved)}")
    for index, (actual, expected) in enumerate(zip(saved, rows), 1):
        for field in COLUMNS:
            if actual.get(field) != expected[field]:
                failures.append(f"record {index} {expected['row_id']} {field}: expected={expected[field]!r} observed={actual.get(field)!r}")
        if None in actual:
            failures.append(f"record {index} has extra fields")
    return failures


def validate(root, output):
    rows, origins, issues, sessions = evaluate(root)
    failures = compare(output / "RESULTS_REGISTER.csv", rows)
    for idx, errors in issues.items():
        for kind, detail in errors.items():
            location = f"{origins[idx]} {rows[idx]['row_id']}" if isinstance(idx, int) else idx
            failures.append(f"{location}: {kind} {detail}")
    return rows, failures


if __name__ == "__main__":
    rows, failures = validate(ROOT, cli(__doc__))
    for line in failures:
        print(line)
    print(f"rows={len(rows)} discrepancies={len(failures)}")
    sys.exit(int(bool(failures)))

