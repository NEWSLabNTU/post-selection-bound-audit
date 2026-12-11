"""Read-only local check that the local nuPlan maps match nuPlan v1.1 logs (engineering evidence only).

1. Maps: reads nuplan-maps-v1.0.json, records which of the four locations are
   present, their versions (compared with the versions we expect for the
   nuplan-maps-v1.0 release), and the identity, SHA-256 and SQLite journal-mode
   header bytes of the metadata file and each map.gpkg.
2. Cities: for the 17 engineering-pilot parents (already exposed; in no run03
   role, not in the historical 100), checks each ledger row against the pinned
   ledgers and the file's size/mtime before opening, reads only log.logfile and
   log.map_version, and picks the first DB (sorted) per city.
3. Alignment: for each picked DB reads only ego_pose.timestamp/x/y (no ORDER BY;
   sorted in Python, so SQLite needs no temp sort file), samples 50 poses evenly
   and measures the distance to the nearest map baseline path (lane and
   lane-connector centre lines) in the map's projected CRS. In-memory controls
   shift the same poses east and north by 5 m and 50 m to show what the test can detect.
   Acceptance thresholds are fixed below before any run.
This tests city, frame and gross geometry; it is not a test of the map version
(the log stores only the location name). SQLite is opened mode=ro&immutable=1
behind a column authorizer; GeoPackages are opened through GDAL >= 3.5.3 with
IMMUTABLE=YES and any GDAL warning is an error; identities are rechecked around
every read. Only one new JSON report is written; any unexpected condition exits 2.
"""
import hashlib
import json
import os
import re
import sqlite3
import stat
import sys
import warnings
from datetime import datetime, timezone
from pathlib import Path

LOCATIONS = ("sg-one-north", "us-ma-boston", "us-nv-las-vegas-strip", "us-pa-pittsburgh-hazelwood")
# Our recollection of the nuplan-maps-v1.0 release; recorded as a comparison, not as ground truth.
EXPECTED_VERSIONS = {"us-ma-boston": "9.12.1817", "us-nv-las-vegas-strip": "9.15.1915",
                     "us-pa-pittsburgh-hazelwood": "9.17.1937", "sg-one-north": "9.17.1964"}
THRESHOLDS = {"median_m_max": 1.0, "p95_m_max": 3.0, "fraction_within_5m_min": 0.95}
VERSION = re.compile(r"[0-9]+(\.[0-9]+)+")
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SIDECARS = ("-journal", "-wal", "-shm")
SAMPLES = 50
PILOT_COUNT = 17
SHIFTS_M = (5.0, 50.0)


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
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns, "ctime_ns": info.st_ctime_ns,
            "inode": info.st_ino}


def no_sidecars(path):
    present = [suffix for suffix in SIDECARS if os.path.lexists(path + suffix)]
    require(not present, "SQLite/GeoPackage sidecar present next to %s: %s" % (path, present))


def hashed(path):
    """SHA-256 and SQLite header bytes 18-19 (1 = rollback journal, 2 = WAL) of one pass over the file."""
    hasher, header = hashlib.sha256(), b""
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            if not header:
                header = chunk[:100]
            hasher.update(chunk)
    journal = list(header[18:20]) if header.startswith(b"SQLite format 3\x00") else None
    return hasher.hexdigest(), journal


def pinned(path, expected):
    data = Path(path).read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected, "pinned input differs: " + path)
    return json.loads(data)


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
        connection.execute("PRAGMA temp_store=MEMORY")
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
    require(isinstance(metadata, dict), "maps metadata must be a JSON object")
    maps = {}
    for location in LOCATIONS:
        entry = metadata.get(location)
        version = entry.get("version") if isinstance(entry, dict) else None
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
        sha, journal = hashed(gpkg)
        require(regular(gpkg, "GPKG " + location) == identity, "GPKG changed while hashed: " + location)
        maps[location] = dict(identity, version=version, sha256=sha, sqlite_write_read_versions=journal,
                              matches_expected_v1_0_version=version == EXPECTED_VERSIONS[location])
    return {"metadata": dict(meta_identity, sha256=hashlib.sha256(raw).hexdigest(), locations_listed=sorted(metadata)),
            "maps": maps}


def cities_section(mini_root, ledger, exposure):
    canonical_path(mini_root, "mini root")
    pilot = exposure["engineering_pilot_parents"]
    excluded = set(exposure["formal_role_exclusions"]["all_roles_D0_V0_A_B"]["parents"])
    require(exposure.get("schema") == "skillformer_p0_history_exposure_v1"
            and len(set(pilot)) == len(pilot) == exposure["engineering_pilot_parent_count"] == PILOT_COUNT
            and all(PARENT.fullmatch(name) for name in pilot) and not excluded & set(pilot),
            "pilot exposure ledger differs")
    rows = sorted((row for row in ledger["nuplan_mini"]["db_files"]
                   if row["filename_parent_candidate_unverified"] in set(pilot)), key=lambda row: row["path"])
    require(rows and {row["filename_parent_candidate_unverified"] for row in rows} == set(pilot), "pilot DB rows differ")
    cities, logs = {}, {}
    for row in rows:
        name, candidate = row["path"], row["filename_parent_candidate_unverified"]
        require("/" not in name and name.endswith(".db") and name.startswith(candidate + "_"), "ledger row differs: " + name)
        path = os.path.join(mini_root, name)
        identity = regular(path, "DB")
        require(identity["size_bytes"] == row["size_bytes"] and identity["mtime_ns"] == row["mtime_ns"],
                "DB size/mtime differs from the ledger: " + name)
        found = query(path, "SELECT logfile, map_version FROM log LIMIT 2", {("log", "logfile"), ("log", "map_version")})
        require(len(found) == 1, "DB must hold exactly one log: " + name)
        logfile, location = found[0]
        require(isinstance(logfile, str) and logfile == name[:-3] and location in LOCATIONS,
                "unexpected log identity or location: " + name)
        logs[name] = location
        cities.setdefault(location, path)
    return cities, logs


def distances(tree, points, shapely, np):
    _, values = tree.query_nearest(points, return_distance=True, all_matches=False)
    values = np.asarray(values, dtype=float)
    require(len(values) == len(points) and np.isfinite(values).all(), "distance computation failed")
    return {"median_m": round(float(np.median(values)), 3), "p95_m": round(float(np.percentile(values, 95)), 3),
            "max_m": round(float(values.max()), 3), "fraction_within_2m": round(float(np.mean(values <= 2.0)), 3),
            "fraction_within_5m": round(float(np.mean(values <= 5.0)), 3)}


def alignment(db_path, gpkg, libs):
    np, pyogrio, shapely = libs
    rows = sorted(query(db_path, "SELECT timestamp, x, y FROM ego_pose",
                        {("ego_pose", "timestamp"), ("ego_pose", "x"), ("ego_pose", "y")}))
    require(len(rows) >= SAMPLES, "too few ego poses")
    picks = [rows[int(i)] for i in np.linspace(0, len(rows) - 1, SAMPLES)]
    path = gpkg["path"]
    identity = {key: gpkg[key] for key in ("path", "size_bytes", "mtime_ns", "ctime_ns", "inode")}
    require(regular(path, "GPKG") == identity, "GPKG changed before it was read")
    no_sidecars(path)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        meta = pyogrio.read_dataframe(path, layer="meta", IMMUTABLE="YES")
        projections = meta[meta["key"] == "projectedCoordSystem"]["value"].tolist()
        require(len(projections) == 1, "map meta must hold exactly one projectedCoordSystem")
        lines = pyogrio.read_dataframe(path, layer="baseline_paths", columns=[], IMMUTABLE="YES")
    no_sidecars(path)
    require(regular(path, "GPKG") == identity, "GPKG changed while it was read")
    source_crs = str(lines.crs)
    lines = lines.to_crs(projections[0])
    tree = shapely.STRtree(lines.geometry.values)
    xy = np.array([(x, y) for _, x, y in picks], dtype=float)
    result = {"db": os.path.basename(db_path), "ego_poses_in_db": len(rows), "samples": SAMPLES,
              "baseline_paths": int(len(lines)), "projection": projections[0], "layer_source_crs": source_crs,
              **distances(tree, shapely.points(xy), shapely, np)}
    result["controls_shifted"] = {"%s_%gm" % (name, shift): distances(tree, shapely.points(xy + vector * shift), shapely, np)
                                  for name, vector in (("east", np.array([1.0, 0.0])), ("north", np.array([0.0, 1.0])))
                                  for shift in SHIFTS_M}
    result["passes_preset_thresholds"] = (result["median_m"] <= THRESHOLDS["median_m_max"]
                                          and result["p95_m"] <= THRESHOLDS["p95_m_max"]
                                          and result["fraction_within_5m"] >= THRESHOLDS["fraction_within_5m_min"])
    return result


def main(argv):
    require(len(argv) == 7, "usage: verify_local_maps_v2.py MAPS_ROOT MINI_ROOT ASSET_LEDGER ASSET_SHA256 "
                            "EXPOSURE_LEDGER EXPOSURE_SHA256 OUTPUT_JSON")
    import numpy as np
    import pyogrio
    import shapely
    import geopandas
    import pyproj
    require(pyogrio.__gdal_version__ >= (3, 5, 3), "GDAL >= 3.5.3 is required for the IMMUTABLE open option")
    maps_root, mini_root, ledger_path, ledger_sha, exposure_path, exposure_sha, output = argv
    canonical_path(output, "output")
    canonical_path(os.path.dirname(output), "output directory")
    require(output.endswith(".json") and not os.path.lexists(output), "output must be a new .json file")
    ledger, exposure = pinned(ledger_path, ledger_sha), pinned(exposure_path, exposure_sha)
    maps = maps_section(maps_root)
    cities, logs = cities_section(mini_root, ledger, exposure)
    checks = {location: alignment(path, maps["maps"][location], (np, pyogrio, shapely))
              for location, path in sorted(cities.items()) if "missing" not in maps["maps"][location]}
    with open(os.path.abspath(__file__), "rb") as handle:
        script_sha = hashlib.sha256(handle.read()).hexdigest()
    report = {"schema": "skillformer_local_map_verification_v2", "maps": maps, "pilot_db_locations": logs,
              "cities_checked": sorted(checks), "cities_without_pilot_log": sorted(set(LOCATIONS) - set(cities)),
              "maps_missing": sorted(k for k, v in maps["maps"].items() if "missing" in v),
              "thresholds": THRESHOLDS, "expected_v1_0_versions": EXPECTED_VERSIONS, "alignment": checks,
              "control_sha256": {"asset_ledger": ledger_sha, "exposure_ledger": exposure_sha},
              "environment": {"python": sys.version.split()[0], "sqlite": sqlite3.sqlite_version,
                              "gdal": pyogrio.__gdal_version_string__, "pyogrio": pyogrio.__version__,
                              "shapely": shapely.__version__, "geopandas": geopandas.__version__,
                              "pyproj": pyproj.__version__, "numpy": np.__version__},
              "limits": "tests city, frame and gross geometry; not the map version; lateral shifts near one lane "
                        "width can alias; one log and 50 poses per city",
              "reads": ["maps metadata and four map.gpkg (hash; meta and baseline_paths geometry)",
                        "log.logfile/log.map_version of the 22 pilot mini DB files",
                        "ego_pose.timestamp/x/y of one pilot DB per city"],
              "script_sha256": script_sha, "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
              "use": "engineering evidence that the local maps match v1.1 logs; not a scientific result"}
    text = json.dumps(report, indent=2) + "\n"
    with open(output, "x", encoding="utf-8") as handle:
        handle.write(text)
    print(json.dumps({"cities_checked": report["cities_checked"], "maps_missing": report["maps_missing"],
                      "passes": {k: v["passes_preset_thresholds"] for k, v in checks.items()}}))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except SystemExit:
        raise
    except Exception as exc:  # Fail closed; the report is written only at the very end.
        print(type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        raise SystemExit(2)
