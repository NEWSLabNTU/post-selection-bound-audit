import csv
import hashlib
import json
from pathlib import Path
import re


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2,
                                    allow_nan=False), encoding="utf-8")


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    allow_nan=False).encode("utf-8")).hexdigest()


def recording(logfile):
    # The seconds timestamp + vehicle identifies the parent recording.
    # Segment start/end frame numbers do not define independent recordings.
    match = re.fullmatch(r"(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)"
                         r"(?:_\d+_\d+)?(?:\.db)?", str(logfile))
    if not match:
        raise ValueError("Unrecognized nuPlan logfile: " + str(logfile))
    return match.group(1)


def token(value):
    if isinstance(value, (bytes, memoryview)):
        return bytes(value).hex()
    value = str(value).lower()
    if not re.fullmatch(r"[0-9a-f]{16}", value):
        raise ValueError("Expected a 16-digit nuPlan token: " + value)
    return value


def file_record(path, hash_file=True):
    p = Path(path).expanduser().resolve()
    result = {"path": str(p), "exists": p.is_file()}
    if p.is_file():
        stat = p.stat()
        result.update(bytes=stat.st_size, mtime_ns=stat.st_mtime_ns)
        if hash_file:
            result["sha256"] = sha(p)
    return result


def write_csv(path, rows, fields):
    with Path(path).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for row in rows:
            w.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict))
                        else v for k, v in row.items()})
