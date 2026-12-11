"""Synthetic self-test of verify_local_maps_v2.py; temp files only (command record, not implementation code)."""
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import tempfile

import geopandas as gpd
import pyogrio
from shapely.geometry import LineString, Point

SCRIPT = "/mnt/d/Codex/Skillformer/aris-handoff/tools/verify_local_maps_v2.py"
PILOTS = ["2021.01.01.00.00.%02d_veh-%d" % (i, i) for i in range(17)]
CITY = {0: "us-nv-las-vegas-strip", 1: "us-ma-boston", 2: "us-pa-pittsburgh-hazelwood"}


def make_gpkg(path, epsg):
    os.makedirs(os.path.dirname(path))
    meta = gpd.GeoDataFrame({"key": ["projectedCoordSystem", "version"], "value": [epsg, "x"]},
                            geometry=[Point(0, 0), Point(0, 0)], crs="EPSG:4326")
    meta.to_file(path, layer="meta", driver="GPKG")
    lines = [LineString([(500000 + i, 4000000 + lane * 3.5) for i in range(0, 4000, 100)]) for lane in range(3)]
    gpd.GeoDataFrame({"fid_": [1, 2, 3]}, geometry=gpd.GeoSeries(lines, crs=epsg).to_crs("EPSG:4326")).to_file(
        path, layer="baseline_paths", driver="GPKG")


def make_db(path, parent, location, offset, rows=200):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE log(logfile TEXT, map_version TEXT)")
        db.execute("INSERT INTO log VALUES (?, ?)", (os.path.basename(path)[:-3], location))
        db.execute("CREATE TABLE ego_pose(timestamp INTEGER, x REAL, y REAL, qw REAL)")
        db.executemany("INSERT INTO ego_pose VALUES (?, ?, ?, 1.0)",
                       [(rows - i, 500000 + i * 0.02 * 1000 / rows * 10, 4000000 + offset, ) for i in range(rows)])
    db.close()


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def run(root, out_name, maps="maps"):
    out = root + "/out/" + out_name
    args = [sys.executable, "-I", "-B", SCRIPT, root + "/" + maps, root + "/mini", root + "/ledger.json",
            sha(root + "/ledger.json"), root + "/exposure.json", sha(root + "/exposure.json"), out]
    result = subprocess.run(args, capture_output=True, text=True)
    return result.returncode, result.stdout.strip()[:300], result.stderr.strip()[-160:], out


def main():
    print("python", sys.version.split()[0], "gdal", pyogrio.__gdal_version_string__)
    root = os.path.realpath(tempfile.mkdtemp())
    for sub in ("out", "mini", "maps"):
        os.makedirs(root + "/" + sub)
    meta = {"us-nv-las-vegas-strip": {"version": "9.15.1915"}, "us-ma-boston": {"version": "9.12.1817"},
            "us-pa-pittsburgh-hazelwood": {"version": "9.17.1937"}}
    json.dump(meta, open(root + "/maps/nuplan-maps-v1.0.json", "w"))
    for location in ("us-nv-las-vegas-strip", "us-ma-boston"):
        make_gpkg("%s/maps/%s/%s/map.gpkg" % (root, location, meta[location]["version"]), "EPSG:32611")
    rows = []
    for index, parent in enumerate(PILOTS):
        name = parent + "_00001_00100.db"
        location = CITY.get(index, "us-nv-las-vegas-strip")
        make_db(root + "/mini/" + name, parent, location, 400.0 if index == 1 else 0.4, rows=60000 if index == 0 else 200)
        info = os.stat(root + "/mini/" + name)
        rows.append({"path": name, "filename_parent_candidate_unverified": parent, "size_bytes": info.st_size,
                     "mtime_ns": info.st_mtime_ns})
    json.dump({"nuplan_mini": {"db_files": rows}}, open(root + "/ledger.json", "w"))
    json.dump({"schema": "skillformer_p0_history_exposure_v1", "engineering_pilot_parents": PILOTS,
               "engineering_pilot_parent_count": 17,
               "formal_role_exclusions": {"all_roles_D0_V0_A_B": {"parents": ["2020.01.01.00.00.00_veh-0"]}}},
              open(root + "/exposure.json", "w"))
    temp_before = set(os.listdir(tempfile.gettempdir()))
    code, out, err, path = run(root, "ok.json")
    print("normal:", code, err or out)
    report = json.load(open(path))
    lv, boston = report["alignment"]["us-nv-las-vegas-strip"], report["alignment"]["us-ma-boston"]
    print("LV median", lv["median_m"], "pass", lv["passes_preset_thresholds"], "controls",
          {k: v["median_m"] for k, v in lv["controls_shifted"].items()})
    print("Boston median", boston["median_m"], "pass", boston["passes_preset_thresholds"])
    print("maps_missing", report["maps_missing"], "env gdal", report["environment"]["gdal"])
    print("sidecars left:", [f for f in os.popen("find %s -name '*-wal' -o -name '*-shm' -o -name '*-journal'" % root)])
    print("new temp entries:", sorted(set(os.listdir(tempfile.gettempdir())) - temp_before - {os.path.basename(root)}))
    print("existing output:", run(root, "ok.json")[0])
    open(root + "/mini/" + PILOTS[0] + "_00001_00100.db-wal", "w").close()
    print("wal sidecar:", run(root, "wal.json")[::2][:2])
    os.remove(root + "/mini/" + PILOTS[0] + "_00001_00100.db-wal")
    os.symlink(root + "/maps", root + "/maps_link")
    print("symlinked maps root:", run(root, "link.json", maps="maps_link")[::2][:2])
    ledger = json.load(open(root + "/ledger.json"))
    ledger["nuplan_mini"]["db_files"][2]["size_bytes"] += 1
    json.dump(ledger, open(root + "/ledger.json", "w"))
    print("ledger size mismatch:", run(root, "size.json")[::2][:2])
    subprocess.run(["rm", "-rf", "--", root])


main()
