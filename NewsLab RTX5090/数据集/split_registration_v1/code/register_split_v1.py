from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(r"D:\Codex\NewsLab RTX5090\数据集\split_registration_v1")
CATALOG = ROOT / "catalog"
SPLITS = ROOT / "splits"
AUDIT = ROOT / "audit"
CODE = ROOT / "code"

EXPANSION = Path(r"D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\data_expansion_audit_v1")
LEDGER = EXPANSION / "recording_ledger.csv"
PARTITION = EXPANSION / "NEW_DATA_PARTITION.json"
RESERVATION = EXPANSION / "confirmation_reservation_v2.json"
MINI = Path(r"D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\autobot_prepare_v1\source\frozen_lists\mini_split.csv")

EXPECTED_LOCAL = {
    LEDGER: "c856ff0b988682af5a52be44490f165acdd0f082c8c24f855e5b9a794c16276e",
    PARTITION: "d385980d4ffc75060b5e3507906c368c868f269db452f2822423da2caf9d82b3",
    RESERVATION: "1324f5f88b0e065623fd5e5782b7c3f34c0a9dca7a4efdc1fa7661d4bcb74fdf",
    MINI: "0f17dad0e68b91c13d8741ffa94f257c381552822d454eb5c32b6b1ef1f488f2",
}
EXPECTED_SUMMARY_SHA256 = "2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5"
EXPECTED_GLOBAL = {"recordings": 1649, "db_shards": 15910, "uncompressed_db_bytes": 2032062726144}

SSH = [
    "ssh.exe", "-o", "BatchMode=yes", "-i", r"C:\Users\12254\.ssh\id_ed25519",
    "thsxw@10.4.42.243",
]
REMOTE_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan"
REMOTE_ZIPS = REMOTE_ROOT + "/zips"
REMOTE_MANIFEST = REMOTE_ROOT + "/manifest"

DB_RE = re.compile(
    r"^(?P<recording>\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-[^_./]+)_(?P<start>\d+)_(?P<end>\d+)\.db$"
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def now_local() -> datetime:
    return datetime.now().astimezone()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def stable_key(value: str) -> bytes:
    return value.encode("utf-8")


def write_bytes_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def write_text_atomic(path: Path, text: str, encoding: str = "utf-8") -> None:
    write_bytes_atomic(path, text.encode(encoding))


def write_json_atomic(path: Path, value) -> None:
    write_text_atomic(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def write_csv_atomic(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="raise", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(tmp, path)


def run_ssh(command: str, stdin: bytes | None = None, timeout: int = 600) -> bytes:
    result = subprocess.run(
        SSH + [command], input=stdin, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=timeout, check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"SSH command failed ({result.returncode}): {command}\n"
            + result.stderr.decode("utf-8", errors="replace")
        )
    return result.stdout


def canonical_day(recording_id: str) -> tuple[str, str, str]:
    if len(recording_id) < 12 or "_veh-" not in recording_id:
        raise ValueError(f"invalid recording id: {recording_id}")
    date = recording_id[:10]
    if not re.fullmatch(r"\d{4}\.\d{2}\.\d{2}", date):
        raise ValueError(f"invalid recording date: {recording_id}")
    vehicle = recording_id.split("_veh-", 1)[1]
    if not vehicle or "_" in vehicle or "/" in vehicle or "." in vehicle:
        raise ValueError(f"invalid vehicle id: {recording_id}")
    return f"{date}_veh-{vehicle}", f"{date}|{vehicle}", vehicle


def load_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def archive_from_filename(filename: str) -> str:
    prefix, suffix = "nuplan-v1.1_", ".zip"
    if not filename.startswith(prefix) or not filename.endswith(suffix):
        raise ValueError(f"unexpected ZIP name: {filename}")
    return filename[len(prefix):-len(suffix)]


def md_table(headers: list[str], rows: list[list[object]], right: set[int] | None = None) -> str:
    right = right or set()
    out = ["| " + " | ".join(headers) + " |"]
    out.append("|" + "|".join("---:" if i in right else "---" for i in range(len(headers))) + "|")
    for row in rows:
        out.append("| " + " | ".join(str(x) for x in row) + " |")
    return "\n".join(out)


def main() -> None:
    started = now_local()
    for directory in (CATALOG, SPLITS, AUDIT, CODE):
        directory.mkdir(parents=True, exist_ok=True)

    input_rows = []
    for path, expected in EXPECTED_LOCAL.items():
        if not path.is_file():
            raise AssertionError(f"missing input: {path}")
        observed = sha256_file(path)
        input_rows.append({"location": str(path), "kind": "local_authoritative_input", "expected_sha256": expected, "observed_sha256": observed, "status": "match" if observed == expected else "mismatch"})
        assert observed == expected, f"input SHA256 mismatch: {path}"

    summary_raw = run_ssh(f"cat {REMOTE_MANIFEST}/SUMMARY.json")
    summary_sha = sha256_bytes(summary_raw)
    assert summary_sha == EXPECTED_SUMMARY_SHA256, "remote SUMMARY.json SHA256 mismatch"
    sha_manifest_raw = run_ssh(f"cat {REMOTE_MANIFEST}/SHA256SUMS.txt")
    sha_manifest_sha = sha256_bytes(sha_manifest_raw)
    write_bytes_atomic(AUDIT / "remote_SUMMARY.json", summary_raw)
    write_bytes_atomic(AUDIT / "remote_SHA256SUMS.txt", sha_manifest_raw)
    input_rows.extend([
        {"location": REMOTE_MANIFEST + "/SUMMARY.json", "kind": "remote_manifest", "expected_sha256": EXPECTED_SUMMARY_SHA256, "observed_sha256": summary_sha, "status": "match"},
        {"location": REMOTE_MANIFEST + "/SHA256SUMS.txt", "kind": "remote_download_hash_manifest", "expected_sha256": "not_predeclared", "observed_sha256": sha_manifest_sha, "status": "recorded"},
    ])
    summary = json.loads(summary_raw.decode("utf-8-sig"))

    expected_archives = set(summary["stats"])
    expected_zip_names = {f"nuplan-v1.1_{name}.zip" for name in expected_archives}
    download_hashes = {}
    for line in sha_manifest_raw.decode("utf-8").splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            download_hashes[Path(parts[1]).name] = parts[0].lower()
    assert expected_zip_names <= set(download_hashes), "download SHA256 manifest lacks one or more DB ZIPs"

    remote_scan = r'''
import glob, json, os, zipfile
root = "/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips"
paths = sorted(glob.glob(root + "/nuplan-v1.1_*.zip"))
for path in paths:
    print(json.dumps({"kind":"archive","zip_name":os.path.basename(path),"zip_bytes":os.path.getsize(path)}, separators=(",",":")))
    with zipfile.ZipFile(path, "r") as zf:
        for index, info in enumerate(zf.infolist()):
            print(json.dumps({"kind":"member","zip_name":os.path.basename(path),"index":index,"member_path":info.filename,"file_size":info.file_size,"compress_size":info.compress_size,"crc32":info.CRC,"compress_type":info.compress_type,"header_offset":info.header_offset,"is_dir":info.is_dir()}, separators=(",",":"), ensure_ascii=False))
'''
    scan_raw = run_ssh("nice -n 19 ionice -c3 python3 -", remote_scan.encode("utf-8"), timeout=1800)
    write_bytes_atomic(AUDIT / "central_directory_raw.jsonl", scan_raw)
    records = [json.loads(line) for line in scan_raw.decode("utf-8").splitlines() if line.strip()]
    archive_meta = {r["zip_name"]: r for r in records if r["kind"] == "archive"}
    members = [r for r in records if r["kind"] == "member"]
    assert set(archive_meta) == expected_zip_names, f"ZIP set mismatch: {set(archive_meta) ^ expected_zip_names}"
    assert len(archive_meta) == 11, "expected exactly 11 DB ZIPs"

    for zip_name, meta in archive_meta.items():
        archive = archive_from_filename(zip_name)
        expected_bytes = int(round(float(summary["stats"][archive]["archive_GB"]) * 1_000_000_000))
        assert meta["zip_bytes"] == expected_bytes, f"ZIP byte mismatch: {zip_name}"

    all_member_keys = [(m["zip_name"], m["member_path"]) for m in members]
    assert len(all_member_keys) == len(set(all_member_keys)), "duplicate central-directory member path within an archive"

    db_members = []
    parse_failures = []
    for m in members:
        if m["is_dir"] or not m["member_path"].lower().endswith(".db"):
            continue
        filename = m["member_path"].replace("\\", "/").rsplit("/", 1)[-1]
        match = DB_RE.fullmatch(filename)
        if not match:
            parse_failures.append({"zip_name": m["zip_name"], "member_path": m["member_path"]})
            continue
        recording_id = match.group("recording")
        vehicle_day, vehicle_day_legacy, vehicle = canonical_day(recording_id)
        db_members.append({
            "archive": archive_from_filename(m["zip_name"]),
            "zip_name": m["zip_name"],
            "member_path": m["member_path"],
            "filename": filename,
            "recording_id": recording_id,
            "vehicle_day": vehicle_day,
            "vehicle_day_legacy": vehicle_day_legacy,
            "vehicle": vehicle,
            "shard_start": match.group("start"),
            "shard_end": match.group("end"),
            "file_size": int(m["file_size"]),
            "compress_size": int(m["compress_size"]),
            "crc32": f"{int(m['crc32']):08x}",
            "compress_type": int(m["compress_type"]),
            "header_offset": int(m["header_offset"]),
        })
    assert not parse_failures, f"unparseable DB members: {parse_failures[:5]}"
    assert len(db_members) == EXPECTED_GLOBAL["db_shards"], f"DB shard total mismatch: {len(db_members)}"
    assert sum(r["file_size"] for r in db_members) == EXPECTED_GLOBAL["uncompressed_db_bytes"], "uncompressed DB byte total mismatch"

    by_recording = defaultdict(list)
    for row in db_members:
        by_recording[row["recording_id"]].append(row)
    assert len(by_recording) == EXPECTED_GLOBAL["recordings"], f"recording total mismatch: {len(by_recording)}"

    recording_rows = {}
    for recording_id, shard_rows in by_recording.items():
        archives = {r["archive"] for r in shard_rows}
        days = {r["vehicle_day"] for r in shard_rows}
        legacy_days = {r["vehicle_day_legacy"] for r in shard_rows}
        vehicles = {r["vehicle"] for r in shard_rows}
        assert len(archives) == len(days) == len(legacy_days) == len(vehicles) == 1, f"non-unique recording metadata: {recording_id}"
        recording_rows[recording_id] = {
            "recording_id": recording_id,
            "vehicle_day": next(iter(days)),
            "vehicle_day_legacy": next(iter(legacy_days)),
            "vehicle": next(iter(vehicles)),
            "archive": next(iter(archives)),
            "db_shards": len(shard_rows),
            "compressed_member_bytes": sum(r["compress_size"] for r in shard_rows),
            "uncompressed_db_bytes": sum(r["file_size"] for r in shard_rows),
        }

    archive_audit = []
    for archive in sorted(expected_archives, key=stable_key):
        rs = [r for r in recording_rows.values() if r["archive"] == archive]
        shards = [r for r in db_members if r["archive"] == archive]
        stat = summary["stats"][archive]
        observed = {
            "archive": archive,
            "zip_name": f"nuplan-v1.1_{archive}.zip",
            "zip_bytes": archive_meta[f"nuplan-v1.1_{archive}.zip"]["zip_bytes"],
            "download_sha256": download_hashes[f"nuplan-v1.1_{archive}.zip"],
            "recordings": len(rs),
            "expected_recordings": int(stat["recordings"]),
            "db_shards": len(shards),
            "expected_db_shards": int(stat["DB_shards"]),
            "compressed_member_bytes": sum(r["compress_size"] for r in shards),
            "uncompressed_db_bytes": sum(r["file_size"] for r in shards),
            "status": "match" if len(rs) == int(stat["recordings"]) and len(shards) == int(stat["DB_shards"]) else "mismatch",
        }
        assert observed["status"] == "match", f"per-archive count mismatch: {archive}"
        archive_audit.append(observed)

    ledger_rows = load_csv(LEDGER)
    core = {r["group"] for r in ledger_rows}
    core_days_legacy = {r["vehicle_day"] for r in ledger_rows}
    assert len(core) == 184 and len(core_days_legacy) == 59, "historical core count mismatch"
    assert core <= set(recording_rows), "historical core recording missing from ZIP catalog"
    core_days = {recording_rows[r]["vehicle_day"] for r in core}
    assert len(core_days) == 59
    for r in ledger_rows:
        assert recording_rows[r["group"]]["vehicle_day_legacy"] == r["vehicle_day"], f"ledger vehicle-day mismatch: {r['group']}"

    partition_data = json.loads(PARTITION.read_text(encoding="utf-8-sig"))
    dev = {r["group"] for r in partition_data["rows"] if r["partition"] == "ordinary_development"}
    sealed = {r["group"] for r in partition_data["rows"] if r["partition"] == "sealed_confirmation"}
    assert len(dev) == 80 and len(sealed) == 20, "development/sealed recording count mismatch"
    assert dev <= set(recording_rows) and sealed <= set(recording_rows), "development/sealed recording missing from ZIP catalog"
    dev_days = {recording_rows[r]["vehicle_day"] for r in dev}
    sealed_days = {recording_rows[r]["vehicle_day"] for r in sealed}
    assert len(dev_days) == 80 and len(sealed_days) == 20, "development/sealed vehicle-day count mismatch"

    reservation = json.loads(RESERVATION.read_text(encoding="utf-8-sig"))
    assert set(reservation["new_groups"]) == sealed, "sealed20 differs from reservation new_groups"
    assert {recording_rows[r]["vehicle_day_legacy"] for r in sealed} == set(reservation["new_vehicle_days"]), "sealed20 vehicle-days differ from reservation"

    mini_rows = load_csv(MINI)
    mini_recordings = set()
    mini_days_legacy = set()
    for row in mini_rows:
        mini_days_legacy.add(row["vehicle_day"])
        mini_recordings.update(x for x in row["recording_names"].split(";") if x)
    assert len(mini_recordings) == 52 and len(mini_days_legacy) == 35, "mini count mismatch"
    assert mini_recordings <= core, "mini is not a subset of train_pool_core"
    assert mini_days_legacy <= core_days_legacy, "mini vehicle-days are not a subset of train_pool_core"

    assert not (core_days & dev_days or core_days & sealed_days or dev_days & sealed_days), "A/B/C vehicle-day overlap"
    extended = {rid for rid, row in recording_rows.items() if row["vehicle_day"] in core_days}
    assert core <= extended and len(extended) >= 184, "invalid train_pool_extended"

    all_days = {r["vehicle_day"] for r in recording_rows.values()}
    candidate_days = all_days - core_days - dev_days - sealed_days
    candidates = {rid for rid, row in recording_rows.items() if row["vehicle_day"] in candidate_days}
    assert len(all_days) == 442, f"unique vehicle-day total mismatch: {len(all_days)}"
    assert len(candidate_days) == 283, f"confirmation vehicle-day total mismatch: {len(candidate_days)}"
    assert len(candidates) == 1020, f"confirmation candidate recording total mismatch: {len(candidates)}"

    candidates_by_day = defaultdict(list)
    for rid in candidates:
        candidates_by_day[recording_rows[rid]["vehicle_day"]].append(rid)
    selected_confirmation = {}
    rank_rows = []
    rank_by_recording = {}
    for day in sorted(candidates_by_day, key=stable_key):
        ranked = sorted(
            ((hashlib.sha256(rid.encode("utf-8")).hexdigest(), rid) for rid in candidates_by_day[day]),
            key=lambda pair: (pair[0], stable_key(pair[1])),
        )
        selected_confirmation[day] = ranked[0][1]
        for rank, (digest, rid) in enumerate(ranked, start=1):
            rank_by_recording[rid] = rank
            rank_rows.append({
                "vehicle_day": day,
                "vehicle_day_legacy": recording_rows[rid]["vehicle_day_legacy"],
                "recording_id": rid,
                "sha256_recording_id_utf8": digest,
                "rank_within_vehicle_day": rank,
                "selected": str(rank == 1).lower(),
                "archive": recording_rows[rid]["archive"],
            })
    confirmation = set(selected_confirmation.values())
    assert len(confirmation) == len(candidate_days) == 283

    archive_city = {
        "train_boston": "boston", "train_pittsburgh": "pittsburgh",
        "train_singapore": "singapore",
        "train_vegas_1": "las_vegas", "train_vegas_2": "las_vegas", "train_vegas_3": "las_vegas",
        "train_vegas_4": "las_vegas", "train_vegas_5": "las_vegas", "train_vegas_6": "las_vegas",
    }
    vehicle_cities = defaultdict(set)
    for row in recording_rows.values():
        if row["archive"] in archive_city:
            vehicle_cities[row["vehicle"]].add(archive_city[row["archive"]])

    def city_for(row: dict) -> tuple[str, str]:
        archive = row["archive"]
        if archive in archive_city:
            return archive_city[archive], "inferred_from_archive_name"
        if archive == "test":
            return "未认证", "unauthenticated_test_archive"
        inferred = sorted(vehicle_cities[row["vehicle"]])
        if archive == "val" and len(inferred) == 1:
            return inferred[0], "inferred_from_unique_vehicle_in_city_archives"
        return "未认证", "unauthenticated_generic_archive"

    for row in recording_rows.values():
        row["city"], row["city_status"] = city_for(row)

    selected_sets = {
        "train_pool_extended": extended,
        "development": dev,
        "sealed20": sealed,
        "confirmation": confirmation,
    }
    selected_days = {name: {recording_rows[r]["vehicle_day"] for r in ids} for name, ids in selected_sets.items()}
    for left, left_days in selected_days.items():
        for right, right_days in selected_days.items():
            if left < right:
                assert not left_days & right_days, f"vehicle-day overlap: {left}, {right}"
                assert not selected_sets[left] & selected_sets[right], f"recording overlap: {left}, {right}"
    assert set().union(*selected_days.values()) == all_days

    categories = {}
    reasons = {}
    for rid, row in recording_rows.items():
        day = row["vehicle_day"]
        if day in core_days:
            category, reason = "train_pool_extended", "vehicle_day belongs to the historical 59-day training boundary"
        elif rid in dev:
            category, reason = "development_selected", "explicit ordinary_development recording"
        elif day in dev_days:
            category, reason = "development_same_day_blocked", "same vehicle-day as development; blocked from training and evaluation selection"
        elif rid in sealed:
            category, reason = "sealed20_selected", "explicit sealed_confirmation recording"
        elif day in sealed_days:
            category, reason = "sealed20_same_day_blocked", "same vehicle-day as sealed20; remains sealed and blocked"
        elif day in candidate_days and rid in confirmation:
            category, reason = "confirmation_selected", "minimum SHA256(recording_id UTF-8) within vehicle-day"
        elif day in candidate_days:
            category, reason = "confirmation_hash_not_selected", "same confirmation vehicle-day but SHA256 rank is not 1"
        else:
            raise AssertionError(f"unclassified recording: {rid}")
        categories[rid], reasons[rid] = category, reason
    assert len(categories) == 1649
    category_counts = Counter(categories.values())
    expected_categories = {
        "train_pool_extended", "development_selected", "sealed20_selected", "confirmation_selected",
        "development_same_day_blocked", "sealed20_same_day_blocked", "confirmation_hash_not_selected",
    }
    assert set(category_counts) <= expected_categories
    for name in expected_categories:
        category_counts.setdefault(name, 0)
    assert sum(category_counts.values()) == 1649
    assert sum(category_counts[name] for name in (
        "train_pool_extended", "development_selected", "sealed20_selected",
        "development_same_day_blocked", "sealed20_same_day_blocked",
    )) == 629

    def split_rows(ids: set[str], split: str) -> list[dict]:
        rows = []
        for rid in sorted(ids, key=stable_key):
            src = recording_rows[rid]
            rows.append({
                "split": split,
                "vehicle_day": src["vehicle_day"],
                "vehicle_day_legacy": src["vehicle_day_legacy"],
                "recording_id": rid,
                "archive": src["archive"],
                "city": src["city"],
                "city_status": src["city_status"],
                "is_train_core": str(rid in core).lower(),
                "selection_sha256": hashlib.sha256(rid.encode("utf-8")).hexdigest() if split == "confirmation" else "",
                "db_shards": src["db_shards"],
                "compressed_member_bytes": src["compressed_member_bytes"],
                "uncompressed_db_bytes": src["uncompressed_db_bytes"],
            })
        return rows

    split_fields = [
        "split", "vehicle_day", "vehicle_day_legacy", "recording_id", "archive", "city", "city_status",
        "is_train_core", "selection_sha256", "db_shards", "compressed_member_bytes", "uncompressed_db_bytes",
    ]
    split_files = {
        "train_pool_core": SPLITS / "train_pool_core_recordings.csv",
        "train_pool_extended": SPLITS / "train_pool_extended_recordings.csv",
        "development": SPLITS / "development_recordings.csv",
        "sealed20": SPLITS / "sealed20_recordings.csv",
        "confirmation": SPLITS / "confirmation_recordings.csv",
    }
    split_ids = {"train_pool_core": core, **selected_sets}
    for name, path in split_files.items():
        write_csv_atomic(path, split_rows(split_ids[name], name), split_fields)

    zip_fields = ["archive", "zip_name", "index", "member_path", "file_size", "compress_size", "crc32", "compress_type", "header_offset", "is_dir"]
    zip_rows = []
    for m in members:
        zip_rows.append({
            "archive": archive_from_filename(m["zip_name"]), "zip_name": m["zip_name"], "index": m["index"],
            "member_path": m["member_path"], "file_size": m["file_size"], "compress_size": m["compress_size"],
            "crc32": f"{int(m['crc32']):08x}", "compress_type": m["compress_type"], "header_offset": m["header_offset"],
            "is_dir": str(bool(m["is_dir"])).lower(),
        })
    zip_rows.sort(key=lambda r: (stable_key(r["archive"]), stable_key(r["member_path"]), int(r["index"])))
    write_csv_atomic(CATALOG / "all_zip_members.csv", zip_rows, zip_fields)

    db_fields = ["archive", "zip_name", "member_path", "filename", "recording_id", "vehicle_day", "vehicle_day_legacy", "vehicle", "shard_start", "shard_end", "file_size", "compress_size", "crc32", "compress_type", "header_offset"]
    db_members.sort(key=lambda r: (stable_key(r["archive"]), stable_key(r["vehicle_day"]), stable_key(r["recording_id"]), stable_key(r["member_path"])))
    write_csv_atomic(CATALOG / "all_db_members.csv", db_members, db_fields)

    all_recording_rows = []
    for rid in sorted(recording_rows, key=stable_key):
        row = recording_rows[rid]
        all_recording_rows.append({
            **row,
            "is_train_core": str(rid in core).lower(),
            "category": categories[rid],
            "category_reason": reasons[rid],
            "confirmation_hash_rank": rank_by_recording.get(rid, ""),
        })
    recording_fields = ["recording_id", "vehicle_day", "vehicle_day_legacy", "vehicle", "archive", "city", "city_status", "db_shards", "compressed_member_bytes", "uncompressed_db_bytes", "is_train_core", "category", "category_reason", "confirmation_hash_rank"]
    write_csv_atomic(CATALOG / "all_recordings.csv", all_recording_rows, recording_fields)

    allow_ids = extended | dev
    allow_rows = []
    for row in db_members:
        rid = row["recording_id"]
        if rid not in allow_ids:
            continue
        allow_rows.append({
            "split": "train_pool_extended" if rid in extended else "development",
            "is_train_core": str(rid in core).lower(),
            "vehicle_day": row["vehicle_day"], "recording_id": rid, "archive": row["archive"],
            "member_path": row["member_path"], "uncompressed_db_bytes": row["file_size"], "compressed_member_bytes": row["compress_size"],
        })
    assert {r["recording_id"] for r in allow_rows} == allow_ids
    allow_rows.sort(key=lambda r: (stable_key(r["split"]), stable_key(r["vehicle_day"]), stable_key(r["recording_id"]), stable_key(r["member_path"])))
    write_csv_atomic(SPLITS / "train_extended_development_db_extraction_allowlist.csv", allow_rows, ["split", "is_train_core", "vehicle_day", "recording_id", "archive", "member_path", "uncompressed_db_bytes", "compressed_member_bytes"])

    for row in rank_rows:
        src = recording_rows[row["recording_id"]]
        row["city"], row["city_status"] = src["city"], src["city_status"]
        row["db_shards"] = src["db_shards"]
        row["uncompressed_db_bytes"] = src["uncompressed_db_bytes"]
    rank_rows.sort(key=lambda r: (stable_key(r["vehicle_day"]), int(r["rank_within_vehicle_day"]), stable_key(r["recording_id"])))
    write_csv_atomic(AUDIT / "confirmation_candidates_and_hash_rank.csv", rank_rows, ["vehicle_day", "vehicle_day_legacy", "recording_id", "sha256_recording_id_utf8", "rank_within_vehicle_day", "selected", "archive", "city", "city_status", "db_shards", "uncompressed_db_bytes"])

    blocked_categories = {"development_same_day_blocked", "sealed20_same_day_blocked", "confirmation_hash_not_selected"}
    unselected_rows = []
    for rid in sorted((r for r in recording_rows if categories[r] in blocked_categories), key=stable_key):
        src = recording_rows[rid]
        unselected_rows.append({
            "category": categories[rid], "reason": reasons[rid], "vehicle_day": src["vehicle_day"], "recording_id": rid,
            "archive": src["archive"], "city": src["city"], "city_status": src["city_status"], "db_shards": src["db_shards"],
            "compressed_member_bytes": src["compressed_member_bytes"], "uncompressed_db_bytes": src["uncompressed_db_bytes"],
            "confirmation_hash_rank": rank_by_recording.get(rid, ""),
        })
    write_csv_atomic(AUDIT / "unselected_recordings.csv", unselected_rows, ["category", "reason", "vehicle_day", "recording_id", "archive", "city", "city_status", "db_shards", "compressed_member_bytes", "uncompressed_db_bytes", "confirmation_hash_rank"])

    mini_check_rows = []
    for rid in sorted(mini_recordings, key=stable_key):
        src = recording_rows[rid]
        mini_check_rows.append({"recording_id": rid, "vehicle_day": src["vehicle_day"], "in_train_pool_core": "true", "in_train_pool_extended": "true", "archive": src["archive"]})
    write_csv_atomic(AUDIT / "mini_membership_check.csv", mini_check_rows, ["recording_id", "vehicle_day", "in_train_pool_core", "in_train_pool_extended", "archive"])

    overlap_rows = []
    for left in selected_sets:
        for right in selected_sets:
            overlap_rows.append({"left": left, "right": right, "vehicle_day_intersection": len(selected_days[left] & selected_days[right]), "recording_intersection": len(selected_sets[left] & selected_sets[right])})
    write_csv_atomic(AUDIT / "vehicle_day_overlap_matrix.csv", overlap_rows, ["left", "right", "vehicle_day_intersection", "recording_intersection"])
    write_csv_atomic(AUDIT / "archive_count_audit.csv", archive_audit, list(archive_audit[0]))
    write_csv_atomic(AUDIT / "input_inventory.csv", input_rows, ["location", "kind", "expected_sha256", "observed_sha256", "status"])

    def stats(ids: set[str]) -> dict:
        return {
            "recordings": len(ids),
            "vehicle_days": len({recording_rows[r]["vehicle_day"] for r in ids}),
            "db_shards": sum(recording_rows[r]["db_shards"] for r in ids),
            "compressed_member_bytes": sum(recording_rows[r]["compressed_member_bytes"] for r in ids),
            "uncompressed_db_bytes": sum(recording_rows[r]["uncompressed_db_bytes"] for r in ids),
        }

    def distribution(ids: set[str], field: str) -> list[dict]:
        groups = defaultdict(set)
        for rid in ids:
            groups[recording_rows[rid][field]].add(rid)
        result = []
        for key in sorted(groups, key=stable_key):
            result.append({field: key, **stats(groups[key])})
        return result

    extended_delta = extended - core
    set_stats = {
        "train_pool_core": stats(core),
        "train_pool_extended": stats(extended),
        "train_pool_extended_minus_core": stats(extended_delta),
        "development": stats(dev),
        "sealed20": stats(sealed),
        "confirmation_candidates": stats(candidates),
        "confirmation": stats(confirmation),
    }
    distributions = {
        "train_core_by_city": distribution(core, "city"),
        "train_extended_by_city": distribution(extended, "city"),
        "train_delta_by_city": distribution(extended_delta, "city"),
        "train_core_by_archive": distribution(core, "archive"),
        "train_extended_by_archive": distribution(extended, "archive"),
        "train_delta_by_archive": distribution(extended_delta, "archive"),
        "confirmation_candidates_by_city": distribution(candidates, "city"),
        "confirmation_by_city": distribution(confirmation, "city"),
    }

    known_cities = {"boston", "pittsburgh", "singapore", "las_vegas"}
    def known_day_shares(ids: set[str]) -> dict[str, float]:
        day_city = {}
        for rid in ids:
            row = recording_rows[rid]
            if row["city"] in known_cities:
                day_city[row["vehicle_day"]] = row["city"]
        counts = Counter(day_city.values())
        total = sum(counts.values())
        return {city: (counts[city] / total if total else 0.0) for city in sorted(known_cities)}
    train_shares = known_day_shares(extended)
    confirm_shares = known_day_shares(confirmation)
    shift_reasons = []
    for city in sorted(known_cities):
        if confirm_shares[city] > 0 and train_shares[city] == 0:
            shift_reasons.append(f"{city}: absent from extended training but present in confirmation")
        elif abs(train_shares[city] - confirm_shares[city]) > 0.20:
            shift_reasons.append(f"{city}: known-city vehicle-day share differs by more than 20 percentage points")
    domain_shift = {
        "criterion": "flag if a known city is absent on one side or the known-city vehicle-day share differs by >20 percentage points; unauthenticated test rows excluded",
        "train_extended_known_city_vehicle_day_shares": train_shares,
        "confirmation_known_city_vehicle_day_shares": confirm_shares,
        "potential_domain_shift": bool(shift_reasons),
        "reasons": shift_reasons,
    }

    assertions = {
        "input_hashes_match": True,
        "zip_count_11": True,
        "recordings_1649": len(recording_rows) == 1649,
        "db_shards_15910": len(db_members) == 15910,
        "uncompressed_db_bytes_2032062726144": sum(r["file_size"] for r in db_members) == 2032062726144,
        "core_184_recordings_59_days": len(core) == 184 and len(core_days) == 59,
        "mini_subset_core": mini_recordings <= core,
        "core_subset_extended_same_days": core <= extended and {recording_rows[r]["vehicle_day"] for r in extended} == core_days,
        "development_80_recordings_80_days": len(dev) == len(dev_days) == 80,
        "sealed20_20_recordings_20_days": len(sealed) == len(sealed_days) == 20,
        "candidate_1020_recordings_283_days": len(candidates) == 1020 and len(candidate_days) == 283,
        "confirmation_283_recordings_283_days": len(confirmation) == 283 and len({recording_rows[r]["vehicle_day"] for r in confirmation}) == 283,
        "four_logical_sets_vehicle_day_disjoint": all(len(selected_days[a] & selected_days[b]) == 0 for a in selected_days for b in selected_days if a < b),
        "all_442_vehicle_days_covered": set().union(*selected_days.values()) == all_days and len(all_days) == 442,
        "all_1649_recordings_mutually_classified": sum(category_counts.values()) == 1649,
        "abc_vehicle_days_cover_629_recordings": category_counts["train_pool_extended"] + category_counts["development_selected"] + category_counts["sealed20_selected"] + category_counts["development_same_day_blocked"] + category_counts["sealed20_same_day_blocked"] == 629,
        "test_candidates_99_unauthenticated": sum(1 for r in candidates if recording_rows[r]["archive"] == "test") == 99 and all(recording_rows[r]["city"] == "未认证" for r in candidates if recording_rows[r]["archive"] == "test"),
    }
    assert all(assertions.values()), {k: v for k, v in assertions.items() if not v}

    pre_registration_files = sorted(
        [p for p in ROOT.rglob("*") if p.is_file() and p.name not in {"split_registration_v1.json", "SPLIT_REGISTRATION_V1_REPORT.md", "SHA256SUMS.txt", "FAILED.md"} and not p.name.endswith(".tmp")],
        key=lambda p: stable_key(p.relative_to(ROOT).as_posix()),
    )
    artifact_hashes = {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in pre_registration_files}
    registration = {
        "version": "split_registration_v1",
        "created_at": now_local().isoformat(),
        "source": {"host": "10.4.42.243", "user": "thsxw", "remote_root": REMOTE_ROOT, "access": "SSH key; read-only ZIP central directories"},
        "identity_rule": {"recording_id": "basename minus final _NNNNN_NNNNN.db", "vehicle_day": "recording_id first 10 chars + _veh- + vehicle number", "legacy_vehicle_day": "YYYY.MM.DD|NN"},
        "confirmation_selection_rule": "For each eligible vehicle-day, sort by (lowercase SHA256 of exact UTF-8 recording_id, recording_id UTF-8 byte order), select rank 1; no salt.",
        "sealed20_decision": "independent; not merged into confirmation",
        "training_pool_decision": "register core and extended; extended includes every recording on core's 59 vehicle-days; final choice deferred until timestamp-derived hours are measured and before any model result is viewed",
        "future_repartition_rule": "Any transfer of confirmation vehicle-days to training requires a new version and regenerated manifests/hashes before viewing model outcomes; v1 must not be silently edited.",
        "input_sha256": {row["location"]: row["observed_sha256"] for row in input_rows},
        "download_zip_sha256": {name: download_hashes[name] for name in sorted(expected_zip_names, key=stable_key)},
        "archive_audit": archive_audit,
        "set_statistics": set_stats,
        "category_counts": dict(sorted(category_counts.items())),
        "distributions": distributions,
        "domain_shift_audit": domain_shift,
        "assertions": assertions,
        "hours": "待下一阶段从获准解压的训练池 DB 时间戳实测",
        "safety": {"zip_members_opened": False, "db_opened": False, "sql_executed": False, "timestamps_read": False, "labels_read": False, "cuda_used": False, "server_files_modified": False},
        "artifact_sha256_before_registration": artifact_hashes,
    }
    registration_path = ROOT / "split_registration_v1.json"
    write_json_atomic(registration_path, registration)

    def fmt(n: int) -> str:
        return f"{n:,}"

    archive_table = md_table(
        ["归档", "recording", "DB分片", "ZIP字节", "成员压缩字节", "DB未压缩字节", "核对"],
        [[r["archive"], fmt(r["recordings"]), fmt(r["db_shards"]), fmt(r["zip_bytes"]), fmt(r["compressed_member_bytes"]), fmt(r["uncompressed_db_bytes"]), r["status"]] for r in archive_audit],
        {1, 2, 3, 4, 5},
    )
    stats_order = ["train_pool_core", "train_pool_extended", "train_pool_extended_minus_core", "development", "sealed20", "confirmation_candidates", "confirmation"]
    stats_table = md_table(
        ["集合", "recording", "vehicle-day", "DB分片", "成员压缩字节", "DB未压缩字节"],
        [[name, fmt(set_stats[name]["recordings"]), fmt(set_stats[name]["vehicle_days"]), fmt(set_stats[name]["db_shards"]), fmt(set_stats[name]["compressed_member_bytes"]), fmt(set_stats[name]["uncompressed_db_bytes"])] for name in stats_order],
        {1, 2, 3, 4, 5},
    )

    def distribution_table(rows: list[dict], field: str) -> str:
        return md_table(
            [field, "recording", "vehicle-day", "DB分片", "DB未压缩字节"],
            [[r[field], fmt(r["recordings"]), fmt(r["vehicle_days"]), fmt(r["db_shards"]), fmt(r["uncompressed_db_bytes"])] for r in rows],
            {1, 2, 3, 4},
        )

    overlap_table = md_table(
        ["左集合", "右集合", "vehicle-day交集", "recording交集"],
        [[r["left"], r["right"], r["vehicle_day_intersection"], r["recording_intersection"]] for r in overlap_rows],
        {2, 3},
    )
    category_table = md_table(
        ["互斥类别", "recording数"],
        [[k, fmt(v)] for k, v in sorted(category_counts.items())], {1},
    )
    input_table = md_table(
        ["输入", "SHA256", "状态"],
        [[Path(r["location"]).name, r["observed_sha256"], r["status"]] for r in input_rows],
    )

    official_hashes = {path.name: sha256_file(path) for path in split_files.values()}
    official_hashes[registration_path.name] = sha256_file(registration_path)
    hash_table = md_table(["正式文件", "SHA256"], [[k, v] for k, v in sorted(official_hashes.items())])

    report = f"""# nuPlan split_registration_v1 登记报告

生成时间：{now_local().isoformat()}

## 结论

- 登记成功；全部输入门禁和代码断言通过。
- 11个ZIP仅读取中央目录：共 **1,649** 个 recording、**15,910** 个DB分片、**2,032,062,726,144** 未压缩DB字节。
- `train_pool_core` 为184个recording/59个vehicle-day；`train_pool_extended` 为 **{fmt(set_stats['train_pool_extended']['recordings'])}** 个recording，vehicle-day仍为59个。
- 封存20保持独立。确认集从1,020个候选recording、283个未用vehicle-day中按无盐SHA256规则每个vehicle-day机械选择一个recording。
- GPU在开始时被既有任务高负载占用；本任务未使用CUDA、未接触该进程。

## 输入门禁

{input_table}

## 11个归档目录核对

{archive_table}

## 集合规模

{stats_table}

小时数：**待下一阶段从获准解压的训练池DB时间戳实测**。本阶段未按文件名、字节数或均值估算小时数。

## 1,649个recording的互斥归类

{category_table}

A/B/C的159个vehicle-day合计覆盖 **629** 个recording。开发与封存同日但未在原名单中的recording没有进入训练池；详细原因见 `audit/unselected_recordings.csv`。

## vehicle-day与recording互斥矩阵

{overlap_table}

对角线是集合自身规模；非对角线均为0。四个逻辑集合的vehicle-day并集恰为442个，覆盖完整目录。

## 训练池城市分布

### core：按城市

{distribution_table(distributions['train_core_by_city'], 'city')}

### extended：按城市

{distribution_table(distributions['train_extended_by_city'], 'city')}

### extended − core：按城市

{distribution_table(distributions['train_delta_by_city'], 'city')}

### core：按归档

{distribution_table(distributions['train_core_by_archive'], 'archive')}

### extended：按归档

{distribution_table(distributions['train_extended_by_archive'], 'archive')}

### extended − core：按归档

{distribution_table(distributions['train_delta_by_archive'], 'archive')}

城市口径：city-specific训练归档按归档名推断；val只有在同一车号于city-specific归档中唯一对应一个城市时才推断，否则标“未认证”。这不是官方城市标签认证。

潜在域偏移：**{'是' if domain_shift['potential_domain_shift'] else '按预设阈值未触发'}**。判据：{domain_shift['criterion']}。原因：{'；'.join(domain_shift['reasons']) if domain_shift['reasons'] else '无'}。此处只登记风险，未据此调整切分。

## 确认候选与确认集城市分布

### 1,020个候选recording

{distribution_table(distributions['confirmation_candidates_by_city'], 'city')}

### 283个选中recording

{distribution_table(distributions['confirmation_by_city'], 'city')}

test归档的99个候选recording全部为 `未认证 / unauthenticated_test_archive`；最终选中的test recording仍保持未认证，没有按车号猜测城市。

## mini与训练池包含关系

mini的52个recording、35个vehicle-day均满足：`mini ⊆ train_pool_core ⊆ train_pool_extended`。mini只是覆盖标记，没有重复计数。

## 确认集单recording规则的代价

283个确认vehicle-day每天只选择一个recording；其余 **{fmt(category_counts['confirmation_hash_not_selected'])}** 个同日recording因独立性规则闲置，既不进入训练也不进入确认名单。如果训练数据仍不足，只能在查看任何模型结果之前，把部分vehicle-day整体从确认侧拨到训练侧，并建立新版本登记、重做名单和哈希；不得静默修改v1。

## 正式名单和登记文件SHA256

{hash_table}

## 安全与停止点

- 未解压ZIP；未打开任何ZIP成员或DB；未执行SQL；未读取时间戳、schema、标签或结果。
- 未转换、缓存、训练或评估；未使用GPU/CUDA。
- 未修改服务器文件，未访问其他用户目录或操作其他用户进程。
- 后续只有另行授权后，才可按 `train_extended_development_db_extraction_allowlist.csv` 解压extended训练池与名单中的开发集。sealed20、confirmation及blocked recording均不在白名单。
- 本阶段到此停止。
"""
    report_path = ROOT / "SPLIT_REGISTRATION_V1_REPORT.md"
    write_text_atomic(report_path, report)

    final_files = sorted(
        [p for p in ROOT.rglob("*") if p.is_file() and p.name not in {"SHA256SUMS.txt", "FAILED.md"} and not p.name.endswith(".tmp")],
        key=lambda p: stable_key(p.relative_to(ROOT).as_posix()),
    )
    sums = "".join(f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in final_files)
    write_text_atomic(ROOT / "SHA256SUMS.txt", sums, encoding="ascii")

    print(json.dumps({
        "status": "success",
        "elapsed_seconds": (now_local() - started).total_seconds(),
        "set_statistics": set_stats,
        "category_counts": dict(sorted(category_counts.items())),
        "domain_shift": domain_shift,
        "official_hashes": official_hashes,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        ROOT.mkdir(parents=True, exist_ok=True)
        failure = f"# split_registration_v1 FAILED\n\n{now_local().isoformat()}\n\n`{type(exc).__name__}: {exc}`\n"
        write_text_atomic(ROOT / "FAILED.md", failure)
        raise
