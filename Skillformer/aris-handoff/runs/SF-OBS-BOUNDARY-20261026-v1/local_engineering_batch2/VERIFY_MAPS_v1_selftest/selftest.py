"""Synthetic self-test of verify_local_maps_v1.py; temp files only (command record, not implementation code)."""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile

import geopandas as gpd
import numpy as np
from shapely.geometry import LineString, Point

SCRIPT = "/mnt/d/Codex/Skillformer/aris-handoff/tools/verify_local_maps_v1.py"
PILOTS = ["2021.01.01.00.00.01_veh-1", "2021.01.01.00.00.02_veh-2", "2021.01.01.00.00.03_veh-3"]


def make_gpkg(path, epsg):
    os.makedirs(os.path.dirname(path))
    meta = gpd.GeoDataFrame({"key": ["projectedCoordSystem", "version"], "value": [epsg, "x"]},
                            geometry=[Point(0, 0), Point(0, 0)], crs="EPSG:4326")
    meta.to_file(path, layer="meta", driver="GPKG")
    utm = gpd.GeoSeries([LineString([(500000 + i, 4000000) for i in range(0, 2000, 100)])], crs=epsg)
    gpd.GeoDataFrame({"fid_": [1]}, geometry=utm.to_crs("EPSG:4326")).to_file(path, layer="baseline_paths", driver="GPKG")


def make_db(path, parent, location, offset):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE log(logfile TEXT, map_version TEXT)")
        db.execute("INSERT INTO log VALUES (?, ?)", (parent + "_00001_00100", location))
        db.execute("CREATE TABLE ego_pose(timestamp INTEGER, x REAL, y REAL, qw REAL)")
        for i in range(200):
            db.execute("INSERT INTO ego_pose VALUES (?, ?, ?, 1.0)", (i, 500000 + i * 5, 4000000 + offset))
    db.close()


def run(root, out_name):
    out = os.path.join(root, "out", out_name)
    result = subprocess.run([sys.executable, "-I", "-B", SCRIPT, root + "/maps", root + "/mini", root + "/ledger.json",
                             root + "/exposure.json", out], capture_output=True, text=True)
    return result.returncode, result.stdout.strip()[:400], result.stderr.strip()[-200:], out


def main():
    root = os.path.realpath(tempfile.mkdtemp())
    os.makedirs(root + "/out")
    os.makedirs(root + "/mini")
    meta = {"us-nv-las-vegas-strip": {"version": "9.15.1915"}, "us-ma-boston": {"version": "9.12.1817"},
            "us-pa-pittsburgh-hazelwood": {"version": "9.17.1937"}}  # sg-one-north deliberately missing
    os.makedirs(root + "/maps")
    with open(root + "/maps/nuplan-maps-v1.0.json", "w") as handle:
        json.dump(meta, handle)
    for location, version in (("us-nv-las-vegas-strip", "9.15.1915"), ("us-ma-boston", "9.12.1817")):
        make_gpkg("%s/maps/%s/%s/map.gpkg" % (root, location, version), "EPSG:32611")
    # Pittsburgh map listed but its GPKG is absent; Boston log is offset by 400 m to mimic a wrong map.
    make_db(root + "/mini/" + PILOTS[0] + "_00001_00100.db", PILOTS[0], "us-nv-las-vegas-strip", 0.5)
    make_db(root + "/mini/" + PILOTS[1] + "_00001_00100.db", PILOTS[1], "us-ma-boston", 400.0)
    make_db(root + "/mini/" + PILOTS[2] + "_00001_00100.db", PILOTS[2], "us-pa-pittsburgh-hazelwood", 0.5)
    ledger = {"nuplan_mini": {"db_files": [{"path": name + "_00001_00100.db", "filename_parent_candidate_unverified": name}
                                           for name in PILOTS]}}
    exposure = {"schema": "skillformer_p0_history_exposure_v1", "engineering_pilot_parents": PILOTS,
                "engineering_pilot_parent_count": 3}
    json.dump(ledger, open(root + "/ledger.json", "w"))
    json.dump(exposure, open(root + "/exposure.json", "w"))
    code, out, err, path = run(root, "ok.json")
    print("normal:", code, err or out)
    report = json.load(open(path))
    print("maps_missing:", report["maps_missing"], "cities_checked:", report["cities_checked"])
    print("LV median:", report["alignment"]["us-nv-las-vegas-strip"]["median_m"],
          "Boston median:", report["alignment"]["us-ma-boston"]["median_m"])
    print("sidecars left:", [f for f in os.popen("find %s -name '*-wal' -o -name '*-shm' -o -name '*-journal'" % root)])
    print("existing output:", run(root, "ok.json")[0])
    open(root + "/mini/" + PILOTS[0] + "_00001_00100.db-wal", "w").close()
    print("wal sidecar:", run(root, "wal.json")[:3:2])
    os.remove(root + "/mini/" + PILOTS[0] + "_00001_00100.db-wal")
    os.symlink(root + "/maps", root + "/maps_link")
    code = subprocess.run([sys.executable, "-I", "-B", SCRIPT, root + "/maps_link", root + "/mini", root + "/ledger.json",
                           root + "/exposure.json", root + "/out/link.json"], capture_output=True, text=True)
    print("symlinked maps root:", code.returncode, code.stderr.strip()[-90:])
    subprocess.run(["rm", "-rf", "--", root])


main()
