"""Read-only local check that the local nuPlan maps match nuPlan v1.1 logs (engineering evidence only).

1. Maps: reads nuplan-maps-v1.0.json, requires all four locations, and records
   the version, identity and SHA-256 of the metadata file and each map.gpkg.
2. Cities: for the engineering-pilot parents (already exposed; in no run03 role
   and not in the historical 100), reads only log.logfile and log.map_version of
   their local mini DBs, and picks the first DB (sorted) per city.
3. Alignment: for each picked DB reads only ego_pose.timestamp/x/y, samples 50
   poses evenly, and measures the distance from each pose to the nearest map
   baseline path (lane and lane-connector centre lines) in the map's projected
   CRS. A correct map gives metre-scale distances; a wrong city or version does not.
SQLite is opened mode=ro&immutable=1 behind an authorizer limited to those
columns; GeoPackages are opened through GDAL with IMMUTABLE=YES. Sidecar files
(-journal/-wal/-shm) are checked before and after every open. Only one new JSON
report is written. Any unexpected condition exits 2 without output.
"""
import hashlib
import json
import os
import re
import sqlite3
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

LOCATIONS = ("sg-one-north", "us-ma-boston", "us-nv-las-vegas-strip", "us-pa-pittsburgh-hazelwood")
VERSION = re.compile(r"[0-9]+(\.[0-9]+)+")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SIDECARS = ("-journal", "-wal", "-shm")
SAMPLES = 50


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical_path(path, what):
    require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path
            and os.path.realpath(path) == path, what + " must be an absolute, normalized, symlink-free path")


def regular(path, what):
    canonical_path(path, what)
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, what + " must be a regular file with one hard link")
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns}


def no_sidecars(path):
    present = [suffix for suffix in SIDECARS if os.path.lexists(path + suffix)]
    require(not present, "SQLite/GeoPackage sidecar present next to %s: %s" % (path, present))


def sha256(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def query(db_path, sql, allowed):
    def authorizer(action, arg1, arg2, dbname, source):
        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK
        if action == sqlite3.SQLITE_READ and (arg1, arg2) in allowed and dbname == "main" and source is None:
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY
    before = regular(db_path, "DB")
    no_sidecars(db_path)
    connection = sqlite3.connect(Path(db_path).as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        connection.set_authorizer(authorizer)
        rows = connection.execute(sql).fetchall()
    finally:
        connection.close()
    no_sidecars(db_path)
    require(regular(db_path, "DB") == before, "DB changed while it was read")
    return rows


def maps_section(maps_root):
    canonical_path(maps_root, "maps root")
    meta_path = os.path.join(maps_root, "nuplan-maps-v1.0.json")
    meta_identity = regular(meta_path, "maps metadata")
    raw = Path(meta_path).read_bytes()
    require(regular(meta_path, "maps metadata") == meta_identity, "maps metadata changed")
    metadata = json.loads(raw)
    maps = {}
    for location in LOCATIONS:
        version = metadata.get(location, {}).get("version")
        if version is None:
            maps[location] = {"missing": "location not listed in the metadata"}
            continue
        require(isinstance(version, str) and VERSION.fullmatch(version), "map version malformed: " + location)
        gpkg = os.path.join(maps_root, location, version, "map.gpkg")
        if not os.path.lexists(gpkg):
            maps[location] = {"missing": "map.gpkg not present", "version": version}
            continue
        identity = regular(gpkg, "GPKG " + location)
        no_sidecars(gpkg)
        maps[location] = dict(identity, version=version, sha256=sha256(gpkg))
        require(regular(gpkg, "GPKG " + location) == identity, "GPKG changed while hashed: " + location)
    return {"metadata": dict(meta_identity, sha256=hashlib.sha256(raw).hexdigest(),
                             locations_listed=sorted(metadata)), "maps": maps}


def cities_section(mini_root, ledger, exposure):
    canonical_path(mini_root, "mini root")
    pilot = exposure["engineering_pilot_parents"]
    require(exposure.get("schema") == "skillformer_p0_history_exposure_v1"
            and len(set(pilot)) == len(pilot) == exposure["engineering_pilot_parent_count"]
            and all(PARENT.fullmatch(name) for name in pilot), "pilot exposure ledger differs")
    rows = ledger["nuplan_mini"]["db_files"]
    dbs = sorted(row["path"] for row in rows if row["filename_parent_candidate_unverified"] in set(pilot))
    require(dbs and all("/" not in name and name.endswith(".db") for name in dbs), "pilot DB list differs")
    cities, logs = {}, {}
    for name in dbs:
        path = os.path.join(mini_root, name)
        found = query(path, "SELECT logfile, map_version FROM log LIMIT 2", {("log", "logfile"), ("log", "map_version")})
        require(len(found) == 1 and isinstance(found[0][1], str), "DB must hold exactly one log: " + name)
        logfile, location = found[0]
        require(location in LOCATIONS and isinstance(logfile, str) and logfile.split("_veh-")[0] == name.split("_veh-")[0],
                "unexpected log identity or location: " + name)
        logs[name] = location
        cities.setdefault(location, path)
    return cities, logs


def alignment(db_path, gpkg_path):
    import numpy as np
    import pyogrio
    import shapely
    rows = query(db_path, "SELECT timestamp, x, y FROM ego_pose ORDER BY timestamp",
                 {("ego_pose", "timestamp"), ("ego_pose", "x"), ("ego_pose", "y")})
    require(len(rows) >= SAMPLES, "too few ego poses")
    picks = [rows[int(i)] for i in np.linspace(0, len(rows) - 1, SAMPLES)]
    no_sidecars(gpkg_path)
    meta = pyogrio.read_dataframe(gpkg_path, layer="meta", IMMUTABLE="YES")
    projection = meta[meta["key"] == "projectedCoordSystem"]["value"].iloc[0]
    lines = pyogrio.read_dataframe(gpkg_path, layer="baseline_paths", IMMUTABLE="YES").to_crs(projection)
    no_sidecars(gpkg_path)
    tree = shapely.STRtree(lines.geometry.values)
    points = shapely.points([(x, y) for _, x, y in picks])
    _, distances = tree.query_nearest(points, return_distance=True, all_matches=False)
    distances = np.asarray(distances, dtype=float)
    require(len(distances) == SAMPLES and np.isfinite(distances).all(), "distance computation failed")
    return {"db": os.path.basename(db_path), "ego_poses_in_db": len(rows), "samples": SAMPLES,
            "baseline_paths": int(len(lines)), "median_m": round(float(np.median(distances)), 3),
            "p95_m": round(float(np.percentile(distances, 95)), 3), "max_m": round(float(distances.max()), 3),
            "fraction_within_2m": round(float(np.mean(distances <= 2.0)), 3),
            "fraction_within_5m": round(float(np.mean(distances <= 5.0)), 3)}


def main(argv):
    require(len(argv) == 5, "usage: verify_local_maps_v1.py MAPS_ROOT MINI_ROOT ASSET_LEDGER EXPOSURE_LEDGER OUTPUT_JSON")
    maps_root, mini_root, ledger_path, exposure_path, output = argv
    canonical_path(output, "output")
    require(output.endswith(".json") and not os.path.lexists(output), "output must be a new .json file")
    ledger, exposure = (json.loads(Path(path).read_bytes()) for path in (ledger_path, exposure_path))
    maps = maps_section(maps_root)
    cities, logs = cities_section(mini_root, ledger, exposure)
    checks = {location: alignment(path, maps["maps"][location]["path"]) for location, path in sorted(cities.items())
              if "missing" not in maps["maps"][location]}
    with open(os.path.abspath(sys.argv[0]), "rb") as handle:
        script_sha = hashlib.sha256(handle.read()).hexdigest()
    report = {"schema": "skillformer_local_map_verification_v1", "maps": maps,
              "pilot_db_locations": logs, "cities_checked": sorted(checks),
              "cities_without_pilot_log": sorted(set(LOCATIONS) - set(cities)),
              "maps_missing": sorted(k for k, v in maps["maps"].items() if "missing" in v), "alignment": checks,
              "control_sha256": {"asset_ledger": sha256(ledger_path), "exposure_ledger": sha256(exposure_path)},
              "reads": ["maps metadata and four map.gpkg (hash + meta/baseline_paths layers)",
                        "log.logfile/log.map_version of pilot mini DBs", "ego_pose.timestamp/x/y of one DB per city"],
              "script_sha256": script_sha, "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
              "use": "engineering evidence that the local maps match v1.1 logs; not a scientific result"}
    text = json.dumps(report, indent=2) + "\n"
    with open(output, "x", encoding="utf-8") as handle:
        handle.write(text)
    print(json.dumps({"cities_checked": report["cities_checked"], "alignment": checks}))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except SystemExit:
        raise
    except Exception as exc:  # Fail closed; the report is written only at the very end.
        print(type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        raise SystemExit(2)
