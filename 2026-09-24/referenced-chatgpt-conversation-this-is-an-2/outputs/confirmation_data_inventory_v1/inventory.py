"""Outcome-blind data preparation; archive and SQLite work needs no GPU/SDK."""
from collections import Counter, defaultdict
from contextlib import closing, contextmanager
from datetime import datetime, timezone
import hashlib
import heapq
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sqlite3
import stat
import zipfile

GIB = 1024 ** 3
SCENARIO_TYPES = [
    "starting_left_turn", "starting_right_turn",
    "starting_straight_traffic_light_intersection_traversal", "stopping_with_lead",
    "high_lateral_acceleration", "high_magnitude_speed", "low_magnitude_speed",
    "traversing_pickup_dropoff", "waiting_for_pedestrian_to_cross", "behind_long_vehicle",
    "stationary_in_traffic", "near_multiple_vehicles", "changing_lane", "following_lane_with_lead",
]


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def digest_json(value):
    # Match the existing transfer-pilot engine's canonical JSON digest exactly.
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    allow_nan=False).encode()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
    temp.replace(path)


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def signed(value):
    value = dict(value)
    value["signature"] = digest_json(value)
    return value


def verified(path):
    value = read_json(path)
    if digest_json({k: v for k, v in value.items() if k != "signature"}) != value.get("signature"):
        raise ValueError("Manifest signature mismatch: " + str(path))
    return value


@contextmanager
def stage_lock(folder):
    """Reject concurrent writers. flock locks are released after interruptions."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    handle = (folder / ".stage.lock").open("a+")
    try:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            handle.write("0")
            handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        handle.close()


def order_key(seed, kind, identity):
    return hashlib.sha256((str(seed) + "\n" + kind + "\n" + identity).encode()).hexdigest(), identity


def recording_id(logfile):
    name = str(logfile).replace("\\", "/").rsplit("/", 1)[-1]
    match = re.fullmatch(r"(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?(?:\.db)?", name)
    if not match:
        raise ValueError("Cannot determine parent recording: " + name)
    return match.group(1)


def token_hex(value):
    value = bytes(value).hex() if isinstance(value, (bytes, memoryview)) else str(value).lower()
    if not re.fullmatch(r"[0-9a-f]{16}", value):
        raise ValueError("Expected a 16-digit nuPlan token")
    return value


def archive_records(path):
    """Inspect every member for unsafe paths, even members we will not extract."""
    records, seen = [], set()
    with zipfile.ZipFile(path) as archive:
        for item in archive.infolist():
            # orig_filename retains the raw central-directory name; Windows
            # ZipInfo may normalize backslashes before exposing filename.
            name = item.orig_filename
            parts = PurePosixPath(name).parts
            mode = item.external_attr >> 16
            if ("\\" in name or not parts or name.startswith("/") or
                    any(p in {"..", "."} or ":" in p for p in parts) or
                    "\x00" in name or stat.S_ISLNK(mode) or item.flag_bits & 1):
                raise ValueError("Unsafe or encrypted archive member: " + repr(name))
            canonical = str(PurePosixPath(name))
            if canonical in seen:
                raise ValueError("Duplicate archive destination: " + canonical)
            seen.add(canonical)
            records.append(dict(name=name, bytes=item.file_size, compressed_bytes=item.compress_size,
                                crc32=item.CRC, directory=item.is_dir()))
    if not any(r["name"].endswith(".db") and not r["directory"] for r in records):
        raise ValueError("No .db members; expected the Val log-database archive")
    return records


def inspect_zip(args):
    archive = Path(args.zip).resolve()
    records = archive_records(archive)
    databases = [r for r in records if r["name"].endswith(".db") and not r["directory"]]
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    free = shutil.disk_usage(output).free
    report = signed(dict(schema=1, archive=str(archive), archive_bytes=archive.stat().st_size,
                         member_directory_sha256=digest_json(records), database_files=len(databases),
                         database_uncompressed_bytes=sum(r["bytes"] for r in databases),
                         all_uncompressed_bytes=sum(r["bytes"] for r in records), free_bytes=free,
                         reserve_bytes=10 * GIB,
                         enough_space_for_databases=sum(r["bytes"] for r in databases) + 10 * GIB <= free,
                         full_crc_test_performed=False, extraction_performed=False,
                         database_release_content_verified=False, database_members=databases))
    path = output / "zip_inspection.json"
    if path.exists() and verified(path)["member_directory_sha256"] != report["member_directory_sha256"]:
        raise FileExistsError("Preserving inspection of a different archive")
    write_json(path, report)
    print("Database files:", len(databases), flush=True)
    print("Database extraction size: %.2f GiB" % (report["database_uncompressed_bytes"] / GIB), flush=True)
    print("Free: %.2f GiB; reserve: 10 GiB; enough: %s" % (free / GIB, report["enough_space_for_databases"]), flush=True)
    print("Inspection:", path, flush=True)
    return report


def extract_db(args):
    """CRC-verified streaming .db extraction, resumable without overwriting data."""
    source, root, out = Path(args.zip).resolve(), Path(args.data_root).resolve(), Path(args.output)
    records = archive_records(source)
    identity = digest_json(records)
    root.mkdir(parents=True, exist_ok=True)
    state_path = out / "extraction.json"
    with stage_lock(out):
        if state_path.exists():
            state = verified(state_path)
            if state["member_directory_sha256"] != identity or state["data_root"] != str(root):
                raise ValueError("Existing extraction belongs to a different archive or destination")
        else:
            state = dict(schema=1, archive=str(source), member_directory_sha256=identity,
                         data_root=str(root), completed={}, status="in_progress")
        databases = [r for r in records if r["name"].endswith(".db") and not r["directory"]]
        remaining = []
        for record in databases:
            target = root.joinpath(*PurePosixPath(record["name"]).parts)
            if root not in target.resolve().parents:
                raise ValueError("Destination escapes the selected root")
            previous = state["completed"].get(record["name"])
            if previous:
                if (not target.is_file() or target.stat().st_size != previous["bytes"] or
                        target.stat().st_mtime_ns != previous["mtime_ns"]):
                    raise ValueError("Previously verified database changed: " + str(target))
            elif target.exists():
                raise FileExistsError("Untracked database will not be overwritten: " + str(target))
            else:
                remaining.append(record)
        need = sum(r["bytes"] for r in remaining) + 10 * GIB
        free = shutil.disk_usage(root).free
        if free < need:
            raise ValueError("Insufficient data disk: require %.2f GiB free (includes 10 GiB reserve), have %.2f GiB; expand disk first" % (need / GIB, free / GIB))
        state.pop("signature", None)
        write_json(state_path, signed(state))
        with zipfile.ZipFile(source) as archive:
            for index, record in enumerate(remaining, 1):
                target = root.joinpath(*PurePosixPath(record["name"]).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                # Reopening truncates only our unfinished part, never a completed DB.
                part = target.with_suffix(target.suffix + ".extracting")
                digest, size = hashlib.sha256(), 0
                print("Extracting %d/%d: %s" % (index, len(remaining), record["name"]), flush=True)
                with archive.open(record["name"]) as incoming, part.open("wb") as outgoing:
                    for block in iter(lambda: incoming.read(1024 * 1024), b""):
                        outgoing.write(block)
                        digest.update(block)
                        size += len(block)
                # zipfile checks CRC when EOF is read; no partial is promoted on error.
                if size != record["bytes"]:
                    raise ValueError("Uncompressed byte count differs from ZIP directory")
                if target.exists():
                    raise FileExistsError("Another writer created destination: " + str(target))
                part.replace(target)
                state["completed"][record["name"]] = dict(bytes=size, sha256=digest.hexdigest(),
                                                          mtime_ns=target.stat().st_mtime_ns,
                                                          zip_crc_verified=True)
                write_json(state_path, signed(state))
        state.update(status="complete", database_files=len(databases),
                     archive_deleted=False, database_release_content_verified=False)
        write_json(state_path, signed(state))
    print("Verified database extraction complete:", len(databases), flush=True)
    return state


def exclusion_groups(audit):
    summary = audit.get("summary", {})
    if summary.get("inspection_issues") != []:
        raise ValueError("Training/mini audit still contains inspection issues")
    scopes = summary.get("user_reported_training_scopes", {})
    if any(scopes.get(key) != "nuplan-mini" for key in (
            "skillformer_v3", "skillformer_v2", "direct_wayformer", "vae")):
        raise ValueError("Audit lacks the user's mini-only training-scope declaration")
    known = audit.get("known_evidence", {})
    mini = set(known.get("inspected_mini_recordings", []))
    if len(mini) < 52:
        raise ValueError("Audit must enumerate all 52 known mini parent recordings")
    return (mini | set(known.get("old_diagnostic_recordings", [])) |
            set(known.get("observed_cache_recordings", [])))


def _db_metadata(path, types, seed=20261001, cap=100):
    before = path.stat()
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    db.execute("PRAGMA query_only=ON")
    try:
        fields = {row[1] for row in db.execute('PRAGMA table_info("log")')}
        if not {"logfile", "token"}.issubset(fields):
            raise ValueError("Missing log identity schema")
        selected = [f for f in ("logfile", "token", "location", "map_version") if f in fields]
        rows = db.execute("SELECT " + ",".join(selected) + " FROM log").fetchall()
        if len(rows) != 1:
            raise ValueError("Expected exactly one nuPlan log row")
        log = dict(zip(selected, rows[0]))
        result = dict(path=str(path.resolve()), bytes=before.st_size, mtime_ns=before.st_mtime_ns,
                      logfile=log["logfile"], recording=recording_id(log["logfile"]),
                      log_token=token_hex(log["token"]), location=log.get("location"),
                      map_version=log.get("map_version"))
        result["timestamp_range_us"] = list(db.execute(
            "SELECT MIN(timestamp),MAX(timestamp) FROM lidar_pc").fetchone())
        if any(value is None for value in result["timestamp_range_us"]):
            raise ValueError("Database has no lidar timestamps")
        # Scenario tokens are lidar_pc anchors, not scenario_tag primary keys.
        query = """SELECT DISTINCT p.token,p.timestamp,t.type FROM scenario_tag t
                   JOIN lidar_pc p ON p.token=t.lidar_pc_token WHERE t.type IN (%s)
                   ORDER BY p.token,t.type""" % ",".join("?" for _ in types)
        # Keep only the first cap hash-ordered candidates of each DB while
        # streaming the complete tag inventory. Full Val can contain millions
        # of anchors; no-card instances must not retain all of them in RAM.
        heap, current, count = [], None, 0
        def retain(row):
            rank = int(order_key(seed, "scene", row["scenario_token"] + "__0")[0], 16)
            item = (-rank, row["scenario_token"], row)
            if len(heap) < cap:
                heapq.heappush(heap, item)
            elif item[0] > heap[0][0]:
                heapq.heapreplace(heap, item)
        for token, stamp, kind in db.execute(query, types):
            token = token_hex(token)
            if current is None or token != current["scenario_token"]:
                if current is not None:
                    retain(current)
                count += 1
                current = dict(scenario_token=token, seed_timestamp_us=int(stamp), iteration=0,
                               scenario_types=[])
            current["scenario_types"].append(kind)
        if current is not None:
            retain(current)
        result["original_type_tokens"] = count
        after = path.stat()
        if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise ValueError("Database changed during read-only scan")
        return result, [row for rank, token, row in heap]
    finally:
        db.close()


def inventory(args):
    """Freeze candidate order from metadata; this does not select on gains/losses."""
    data_root, audit_path, out = Path(args.data_root).resolve(), Path(args.audit).resolve(), Path(args.output)
    size, seed = int(getattr(args, "size", 100)), int(getattr(args, "seed", 20261001))
    cap = int(getattr(args, "max_candidates_per_recording", 100))
    if size < 1 or cap < 1:
        raise ValueError("Panel size and per-recording candidate cap must be positive")
    if (out / "candidate_plan.json").exists():
        raise FileExistsError("Candidate plan already frozen; use it unchanged")
    audit = read_json(audit_path)
    excluded = exclusion_groups(audit)
    types = list(SCENARIO_TYPES)
    report, grouped, issues = [], defaultdict(list), []
    paths = sorted(data_root.rglob("*.db"))
    if not paths:
        raise ValueError("No extracted databases found")
    for index, path in enumerate(paths, 1):
        print("Read-only DB metadata %d/%d: %s" % (index, len(paths), path.name), flush=True)
        try:
            meta, candidates = _db_metadata(path, types, seed, cap)
            meta["excluded"] = meta["recording"] in excluded
            report.append(meta)
            if not meta["excluded"]:
                for row in candidates:
                    row.update(database=meta["path"], logfile=meta["logfile"], group=meta["recording"],
                               location=meta["location"], database_bytes=meta["bytes"],
                               database_mtime_ns=meta["mtime_ns"], scene_id=row["scenario_token"] + "__0")
                    row["database_timestamp_range_us"] = meta["timestamp_range_us"]
                    # Type priority is fixed lexicographic, never chosen from inference.
                    row["scenario_type"] = sorted(set(row["scenario_types"]))[0]
                    grouped[meta["recording"]].append(row)
        except Exception as exc:
            issues.append(dict(database=str(path), error=type(exc).__name__ + ": " + str(exc)))
    summary = dict(schema=1, database_files=len(paths), excluded_recordings=sorted(excluded),
                   candidate_new_recordings=len(grouped), requested_panel_size=size,
                   scenarios_types=types, inspection_issues=issues, databases=report,
                   inference_performed=False, selection_on_model_outcomes=False)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / "inventory.json", summary)
    if issues:
        raise ValueError("Metadata inspection failed; see inventory.json; no plan selected")
    if len(grouped) < size:
        raise ValueError("Only %d new parent recordings with original tags; need %d; no old mini scenes substituted" % (len(grouped), size))
    groups = []
    for group in sorted(grouped, key=lambda g: order_key(seed, "recording", g)):
        unique = {}
        for row in grouped[group]:
            identity = row["scenario_token"]
            if identity in unique and unique[identity]["database"] != row["database"]:
                raise ValueError("Same scenario token occurs in multiple database files")
            unique[identity] = row
        rows = sorted(unique.values(), key=lambda r: order_key(seed, "scene", r["scene_id"]))
        total_candidates = sum(row["original_type_tokens"] for row in report if row["recording"] == group)
        groups.append(dict(group=group, total_metadata_candidates=total_candidates, candidates=rows[:cap]))
    plan = signed(dict(schema=1, protocol="independent_recording_transfer_confirmation_v1",
                       created_utc=datetime.now(timezone.utc).isoformat(), requested_size=size,
                       selection_seed=seed, model_seed=20260930, candidate_cap=cap,
                       selection_rule="SHA256 recording order; SHA256 scene order; first native-valid N>18 scene per parent; no model outcomes",
                       candidate_type_priority="lexicographic first of the fixed original 14 tags",
                       scenario_types=types, iteration=0, K=18, audit_sha256=sha256(audit_path),
                       excluded_recordings=sorted(excluded), data_root=str(data_root), groups=groups,
                       inference_performed=False))
    write_json(out / "candidate_plan.json", plan)
    print("Candidate new recordings:", len(groups), flush=True)
    print("Frozen candidate plan:", out / "candidate_plan.json", flush=True)
    print("No native feature extraction or model inference performed.", flush=True)
    return plan

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Read-only new nuPlan recording inventory; no model inference")
    parser.add_argument("--data-root", required=True)
    parser.add_argument("--audit", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--size", type=int, default=100)
    parser.add_argument("--seed", type=int, default=20261001)
    parser.add_argument("--max-candidates-per-recording", type=int, default=100)
    inventory(parser.parse_args())

if __name__ == "__main__":
    main()