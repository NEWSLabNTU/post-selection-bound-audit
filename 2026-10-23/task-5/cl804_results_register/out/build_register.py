"""Build one CL804 register. Run from any directory with Python 3.9+."""
import argparse
import csv
import hashlib
import io
import json
import os
import re
import stat
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
TASK = "cl804_results_register"
FIELDS = "row_id,line,quantity_plain_zh,quantity_plain_en,quantity_symbol,unit,model,dataset,split,seed,nature,registration_ref,source_path,source_sha256,locator_kind,locator,status,superseded_by,reason,gate_ref".split(",")
COLUMNS = FIELDS + ["value_text", "value", "row_check"]
ENUMS = {"nature": {"exploratory", "confirmatory", "descriptive", "control", "check"},
         "status": {"current", "superseded", "corrected"},
         "locator_kind": {"csv_cell", "json_key", "text_line_regex", "report_line"}}
PROTECTED = re.compile(r"truth|真值|sealed|封存|_sealed|DEV_TRUTH|confirmation", re.I)
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][+-]?[0-9]+)?")
SUMMARY = ("pooled", "3seed_mean")


class Issue(ValueError):
    def __init__(self, kind, detail):
        super().__init__(detail)
        self.kind = kind


def sha(data):
    return hashlib.sha256(data).hexdigest()


def guard(root, reference):
    parts = reference.replace("/", "\\").split("\\")
    if parts[0] != "T5" or len(parts) < 2:
        raise Issue("path_invalid", reference)
    rel = parts[1:]
    if PROTECTED.search("/".join(rel)) or rel[0].lower().endswith("_s") or "judgement" in rel[0].lower():
        raise Issue("protected_path", reference)
    if any(not p or p in (".", "..") or p.endswith((" ", ".")) or
           re.search(r'[<>:"|?*\x00-\x1f~]', p) or Path(p).is_reserved() for p in rel):
        raise Issue("path_invalid", reference)
    path = root
    for part in rel:
        path = path / part
        try:
            meta = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(meta.st_mode) or getattr(meta, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise Issue("path_link", reference)
    return path


def ref(root, path):
    return "T5\\" + str(path.relative_to(root)).replace("/", "\\")


def destinations(directory):
    directory = directory.absolute()
    directory.relative_to(OUT)
    return guard(ROOT, ref(ROOT, directory))


def entries(root, directory):
    for child in sorted(directory.iterdir(), key=lambda p: p.name):
        yield guard(root, ref(root, child))


def json_pairs(pairs):
    obj = {}
    for key, val in pairs:
        if key in obj:
            raise Issue("locator_multiple", "duplicate JSON object key: " + key)
        obj[key] = val
    return obj


def extract(content, kind, locator):
    if kind == "csv_cell":
        terms = [term.strip() for term in locator.split(";")]
        if not terms[0].startswith("column=") or len(terms) < 2:
            raise Issue("locator_syntax", locator)
        column = terms[0][7:]
        conditions = []
        for term in terms[1:]:
            m = re.fullmatch(r"where=(.+?)==(.*)", term)
            if not m:
                raise Issue("locator_syntax", term)
            conditions.append(m.groups())
        reader = csv.DictReader(io.StringIO(content, newline=""), strict=True)
        names = reader.fieldnames or []
        if len(names) != len(set(names)) or any(k not in names for k in [column] + [k for k, v in conditions]):
            raise Issue("locator_columns", locator)
        hits = []
        for record in reader:
            if None in record or None in record.values():
                raise Issue("source_format", "ragged CSV record")
            if all(record[k] == v for k, v in conditions):
                hits.append(record[column])
    elif kind == "json_key":
        obj = json.loads(content, parse_float=str, parse_int=str, object_pairs_hook=json_pairs,
                         parse_constant=lambda x: invalid_constant(x))
        for key in locator.split("."):
            if isinstance(obj, dict) and key in obj:
                obj = obj[key]
            elif isinstance(obj, list) and re.fullmatch(r"[0-9]+", key) and int(key) < len(obj):
                obj = obj[int(key)]
            else:
                raise Issue("locator_zero", locator)
        if isinstance(obj, (list, dict)):
            raise Issue("locator_non_scalar", locator)
        return obj if isinstance(obj, str) else json.dumps(obj)
    else:
        m = re.fullmatch(r"line=([1-9][0-9]*);\s*regex=(.+)", locator)
        if not m:
            raise Issue("locator_syntax", locator)
        pattern = re.compile(m[2])
        if pattern.groups != 1:
            raise Issue("locator_groups", locator)
        lines = content.replace("\r\n", "\n").replace("\r", "\n").splitlines()
        n = int(m[1])
        hits = [x.group(1) for x in pattern.finditer(lines[n-1])] if n <= len(lines) else []
    if len(hits) != 1:
        raise Issue("locator_zero" if not hits else "locator_multiple", f"{len(hits)} matches for {locator}")
    if hits[0] is None:
        raise Issue("locator_zero", "capture group did not participate")
    return hits[0]


def invalid_constant(x):
    raise Issue("source_format", "invalid JSON constant " + x)


def quantity(row):
    return row["quantity_symbol"] if row["quantity_symbol"] not in ("", "-") else row["quantity_plain_zh"]


def group(row):
    return row["model"], row["dataset"], row["split"]


def read_inputs(root):
    sources = guard(root, "T5\\" + TASK + "\\sources")
    rows, origins, issues, sessions = [], [], defaultdict(dict), {}
    for folder in entries(root, sources):
        if not folder.is_dir():
            continue
        csvpath = guard(root, ref(root, folder / "RESULT_SOURCES.csv"))
        notes = guard(root, ref(root, folder / "NOTES.md"))
        files = [p.name for p in (csvpath, notes) if p.is_file()]
        sessions[folder.name] = files
        if not csvpath.is_file():
            continue
        content = csvpath.read_bytes().decode("utf-8-sig")
        reader = csv.reader(io.StringIO(content, newline=""), strict=True)
        header = next(reader, [])
        header_ok = content.splitlines()[:1] == [",".join(FIELDS)]
        if not header_ok:
            issues[folder.name]["header"] = "input header differs from Step 1"
        for idx, cells in enumerate(reader, 1):
            row = dict.fromkeys(COLUMNS, "")
            row.update({k: v for k, v in zip(header, cells) if k in FIELDS})
            i = len(rows)
            if not header_ok:
                issues[i]["header"] = folder.name
            if len(cells) != len(header):
                issues[i]["row_width"] = f"cells {len(cells)}, columns {len(header)}"
            rows.append(row)
            origins.append(f"{folder.name} / record {idx}")
    return rows, origins, issues, sessions


def evaluate(root):
    rows, origins, issues, sessions = read_inputs(root)
    ids = Counter(r["row_id"] for r in rows)
    current = defaultdict(list)
    content_cache = {}
    for i, r in enumerate(rows):
        errors = issues[i]
        for k, allowed in ENUMS.items():
            if r[k] not in allowed:
                errors["invalid_" + k] = r[k]
        if not r["row_id"] or ids[r["row_id"]] != 1:
            errors["row_id"] = r["row_id"]
        if group(r) != ("AutoBot", "nuPlan", "dev"):
            errors["scope"] = str(group(r))
        if r["status"] == "current":
            current[(quantity(r), *group(r), r["seed"])].append(i)
            if r["superseded_by"] != "-":
                errors["superseded_by"] = r["superseded_by"]
        elif r["status"] in ("superseded", "corrected"):
            target = r["superseded_by"]
            if not (target != r["row_id"] and ids.get(target) == 1):
                try:
                    if not guard(root, target).is_file():
                        raise Issue("missing", target)
                except (Issue, OSError):
                    errors["superseded_by"] = target
        try:
            path = guard(root, r["source_path"])
            if "scope" in errors or "header" in errors:
                continue
            if path not in content_cache:
                data = path.read_bytes()
                content_cache[path] = (sha(data), data)
            digest, data = content_cache[path]
            if digest != r["source_sha256"].lower():
                raise Issue("digest_mismatch", "observed " + digest)
            if r["locator_kind"] in ENUMS["locator_kind"]:
                value = extract(data.decode("utf-8-sig"), r["locator_kind"], r["locator"])
                r["value_text"] = value
                if NUMBER.fullmatch(value.strip()):
                    r["value"] = str(Decimal(value.strip()))
        except Issue as e:
            errors[e.kind] = str(e)
        except OSError as e:
            errors["source_io"] = str(e)
        except (ValueError, ArithmeticError, re.error, csv.Error) as e:
            errors["source_format"] = str(e)
    for indices in current.values():
        if len(indices) > 1:
            for i in indices:
                issues[i]["duplicate_current"] = ", ".join(rows[j]["row_id"] for j in indices)
    for i, r in enumerate(rows):
        r["row_check"] = "|".join(sorted(issues[i])) or "PASS"
    return rows, origins, issues, sessions


def write_csv(path, fields, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        writer.writerows(rows)


def build(root, output):
    output = destinations(output)
    output.mkdir(parents=True, exist_ok=True)
    rows, origins, issues, sessions = evaluate(root)
    write_csv(output / "RESULTS_REGISTER.csv", COLUMNS, rows)
    lines = ["# CL804 输入与问题", "", "## 已收到的会话", ""]
    lines += [f"- {s} — {', '.join(files) or '尚无交付文件'}" for s, files in sessions.items()]
    lines += ["", "## 问题行", ""]
    for i, errors in issues.items():
        for k, detail in sorted(errors.items()):
            item = f"{origins[i]} / {rows[i]['row_id']}" if isinstance(i, int) else i
            lines.append(f"- {item} — {k} — {detail}")
    if not any(issues.values()):
        lines.append("无。")
    with (output / "PROBLEMS.md").open("x", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return rows, origins, issues, sessions


def cli(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--output", type=Path, default=OUT, help="Fresh output location under CL804/out")
    return destinations(parser.parse_args().output)


if __name__ == "__main__":
    result, _, issues, sessions = build(ROOT, cli(__doc__))
    print(f"sessions={len(sessions)} rows={len(result)} problem_rows={sum(r['row_check'] != 'PASS' for r in result)}")

