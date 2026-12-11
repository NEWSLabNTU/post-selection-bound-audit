"""Read registered nuPlan ego waypoints on 243 and publish coordinate-free census results.

CL999E held-out copy of run_db_anchor_census.py (4f3f150e). usage: python -I -B -u this.py RUN [dev|ho7b]
Mode dev (the default) is the original dev census, unchanged. Mode ho7b changes only the window side:
  1. the windows are the 4817 held-out windows of the 241 attribute file (RUN/inputs/window_attributes.csv),
     cross-checked against the production root's list, Task B and Task D (digest-pinned) and its converted scenes;
     their block label is "ho7b" (dev blocks X/Y/other and the X/Y residual counts do not apply);
  2. the dev unblind permit is replaced by the digests of the signed 7b approval records, checked before anything
     else is read;
  3. window-side databases are read from the production root's unpacked DB root.
The training side, both thresholds, the city certification set and the state names are unchanged."""
import bisect
import collections
import csv
import gzip
import hashlib
import io
import json
import math
import os
from pathlib import Path
import sqlite3
import sys
import time
from datetime import datetime, timedelta, timezone

from nuplan.database.nuplan_db import nuplan_scenario_queries as sdk
from nuplan.database.nuplan_db.nuplan_db_utils import get_lidarpc_sensor_data

BASE = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
PROJECT = Path("/mnt/disk1/thsxw/cl417_exposure")
DB_ROOT = BASE / "data/extracted/nuplan_v1.1_split_v2"
RUN = Path(sys.argv[1])
MODE = sys.argv[2] if len(sys.argv) > 2 else "dev"
if MODE not in ("dev", "ho7b"):
    raise ValueError("mode must be dev or ho7b")
IN = RUN / "inputs"
APPROVAL = "d8a5bdb6569026271920b58a221dc7390285fc6006da2a543c9932b10d6f4641"
SDK_SHA = "f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71"
TAIPEI = timezone(timedelta(hours=8))
PURPOSE = "cl417_historical_anchor_census" if MODE == "dev" else "cl999e_ho7b_exposure_census"
LISTS = ("m0", "mX", "mY")
BLOCKS = ("X", "Y", "other") if MODE == "dev" else ("ho7b",)
WINDOW_SIDE = "dev" if MODE == "dev" else "ho7b"
HO_ROOT = BASE / "cl999_heldout_build"
HO_DB_ROOT = HO_ROOT / "dbroot"
HO_SHA = {"list": "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494",
          "task_b": "6127aa240e4ea6a316d3ccc9a46f2159de0eb1afe45e6bc3896ca5fd0975bce1",
          "task_d": "a7920dfb201db3194bb4796a439a0a202be4f02c8b94d6fb3e8f476f2560e916",
          "attributes": "c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430",
          "approval_signed": "14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a",
          "approval_draft": "816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f"}
HO_WINDOWS = 4817
LEVELS = {"tight": (100, 10_000_000), "wide": (300, 60_000_000)}
MAPS = {"las_vegas": "us-nv-las-vegas-strip", "boston": "us-ma-boston",
        "pittsburgh": "us-pa-pittsburgh-hazelwood", "singapore": "sg-one-north"}
CITY_CERTIFICATION = {"inferred_from_archive_name", "inferred_from_unique_vehicle_in_city_archives"}
PINS = {}


def now():
    return datetime.now(TAIPEI).isoformat()


def digest(path):
    with path.open("rb") as f:
        hash_ = hashlib.sha256()
        for block in iter(lambda: f.read(1_048_576), b""):
            hash_.update(block)
    return hash_.hexdigest()


def bind(path, sha):
    observed = digest(path)
    if observed != sha:
        raise ValueError(f"input SHA differs: {path}")
    PINS[str(path)] = sha
    return path


def load(path, sha):
    return json.loads(bind(path, sha).read_bytes())


def read_csv(path, sha, zipped=False):
    path = bind(path, sha)
    op = gzip.open if zipped else Path.open
    with op(path, "rt", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def publish(name, value, compress=False):
    path = RUN / name
    data = (json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(",", ":")) + "\n").encode()
    with path.open("xb") as out:
        out.write(gzip.compress(data, mtime=0) if compress else data)
    return {"path": str(path), "sha256": digest(path), "bytes": path.stat().st_size}


def member_keys(ref):
    path, sha = ref
    with bind(Path(path), sha).open() as stream:
        values = set()
        for line in stream:
            row = json.loads(line)
            key = row["root_id"], row["record_key"]
            if key in values:
                raise ValueError(f"repeated actual member in {path}")
            values.add(key)
    return values


def unique_index(rows, key):
    out = {}
    for row in rows:
        index = key(row)
        if index in out:
            raise ValueError(f"duplicate identity: {index}")
        out[index] = row
    return out


def anchor_key(row):
    return row["recording_id"], int(row["actual_anchor_timestamp_us"])


def history_member(row, token_field, path_field):
    token = row[token_field].lower()
    path = Path(row[path_field].replace("\\", "/"))
    if path.is_absolute() or ".." in path.parts or len(bytes.fromhex(token)) != 8:
        raise ValueError("invalid registered history member")
    return token, path.as_posix()


def city(row):
    if row["city_status"] in CITY_CERTIFICATION and row["city"] in MAPS:
        return row["city"]
    return None


def verify_order(rows):
    previous = {}
    for r in rows:
        recording, ts = anchor_key(r)
        if recording in previous and ts <= previous[recording]:
            raise ValueError(f"registered anchors are not monotone in {recording}")
        previous[recording] = ts


def input_rows():
    p1 = load(PROJECT / "p1/P1_P2_RESULT.json",
              "3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d")
    train_registry = unique_index(
        read_csv(PROJECT / "p1/work/train_pool_v2_recordings.csv", p1["inputs"]["train_pool_v2_recordings.csv"]),
        lambda row: row["recording_id"])
    if MODE == "dev":
        dev_registry = unique_index(read_csv(IN / "development_v2_full_recordings.csv",
            "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df"), lambda row: row["recording_id"])
        authority = load(IN / "authority.json", "288c91256d921160f214aee4122b8e6f7f70b6e9d65dfb3ea214d7cfc691bf22")
        roster = load(IN / "roster.json", "dd3e02b66d7a8fbb29ca1518921d10eb61b0412f90feefa183a64927cca9aefa")
        identity = load(IN / "identity_fields.json", "6213ff1e6beff5fcf3956bba6a3174e4045d9c139acde7f359baaee722d79e8a")
        if collections.Counter(roster.values()) != {"X":16,"Y":10,"other":14} or set(roster) != set(identity):
            raise ValueError("dev roster differs")
    native = member_keys(p1["formal_manifest"])
    mx = member_keys((PROJECT / "mx/inputs/frozen/frozen_h_manifest.jsonl",
                      p1["arms"]["M_X"]["frozen_manifest_sha256"]))
    my = member_keys((PROJECT / "my/inputs/frozen/frozen_h_manifest.jsonl",
                      p1["arms"]["M_Y"]["frozen_manifest_sha256"]))
    if (len(native),len(mx),len(my)) != (705832,529498,526206) or not (mx <= native and my <= native):
        raise ValueError("formal membership counts differ")

    scene_members = {}
    for root in p1["per_root"]:
        item = root["scene_manifest"]
        for scene in load(Path(item["path"]), item["sha256"])["scenes"]:
            key = root["root_id"], str(scene["scenario_id"])
            if key in scene_members:
                raise ValueError("duplicate scene in a formal root")
            scene_members[key] = anchor_key(scene)
    scenemask = {}
    observed = set()
    index, sha = p1["index"]
    with gzip.open(bind(Path(index),sha), "rt",encoding="utf-8",newline="") as handle:
        for root, sample, scene, recording, day in csv.reader(handle,delimiter="\t"):
            member = root, sample
            if member not in native or member in observed:
                raise ValueError("P1 member is outside or duplicated in original membership")
            observed.add(member)
            scene_key = root, scene
            rec, ts = scene_members[scene_key]
            if rec != recording or train_registry[rec]["vehicle_day"] != day:
                raise ValueError("train recording or vehicle day differs")
            key = scene, rec, ts
            bits = 1 | (2 if member in mx else 0) | (4 if member in my else 0)
            scenemask[key] = scenemask.get(key,0) | bits
    if observed != native or len(scenemask) != 69149:
        raise ValueError("P1 scene coverage differs")

    sha = "355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3"
    train_rows = read_csv(BASE / f"code/task_D_batch6_recovery_v0_5/inputs/by_sha/{sha}/train_anchors_stride_02s_cap500.csv.gz",
                          sha, zipped=True)
    verify_order(train_rows)
    train_anchors = unique_index(train_rows,anchor_key)
    if len(train_anchors) != len(scenemask):
        raise ValueError("Task A training anchor coverage differs")
    train = []
    for (scene,rec,ts),mask in scenemask.items():
        row = train_anchors[(rec,ts)]
        reg = train_registry[rec]
        token,path = history_member(row,"actual_anchor_token","member_path")
        if row["vehicle_day"] != reg["vehicle_day"]:
            raise ValueError("Task A vehicle day differs")
        train.append(dict(key=scene,recording=rec,day=reg["vehicle_day"],timestamp=ts,token=token,db=path,
                          map_expected=None,city=city(reg),mask=mask))
    if len({(r["key"],r["token"]) for r in train}) != len(train):
        raise ValueError("training scene/anchor repeats")
    if MODE == "ho7b":
        return (train,) + ho7b_windows()

    dev_b = read_csv(BASE/"runtime/task_B_dev_manifest_2026-10-23_v3/run_v1/dev_anchors.csv",
                 "fbd23945ec9d103de62f61174c8f7a61fdd9ea5dd26aab8d122a4798b1c61890")
    verify_order(dev_b)
    bmap = unique_index(dev_b,anchor_key)
    cb = load(BASE/"runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json",
              "7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d")
    cbmap = unique_index(cb["rows"],anchor_key)
    dm = load(BASE/"code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json",
              "31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75")
    dmmap = unique_index(dm["scenes"],anchor_key)
    authmap = {(r["recording"],int(r["actual_anchor_timestamp_us"])) for r in authority.values()}
    if not (authmap == set(cbmap) == set(bmap) == set(dmmap)) or len(authmap) != len(authority) or len(authority)!=2915:
        raise ValueError("dev freeze and source anchor populations differ")
    dev = []
    for wid, row in authority.items():
        rec,ts = row["recording"],int(row["actual_anchor_timestamp_us"])
        orig = cbmap[(rec,ts)]
        manifest = dmmap[(rec,ts)]
        b = bmap[(rec,ts)]
        reg = dev_registry[rec]
        token,path = history_member(orig,"actual_anchor_token","member_path")
        if (token,path)!=history_member(b,"canonical_actual_anchor_token","canonical_member_path"):
            raise ValueError("Task B anchor identity differs")
        if not (row["vehicle_day"] == reg["vehicle_day"] == b["vehicle_day"]
                and row["block"] == roster[row["vehicle_day"]] and b["split"] == reg["split"]
                and str(manifest["scenario_id"]) == orig["start_token"]
                and wid == f"{rec}|{ts}|ego"):
            raise ValueError("frozen dev key, block or C-bound scenario differs")
        dev.append(dict(key=wid,recording=rec,day=row["vehicle_day"],timestamp=ts,token=token,db=path,
                        block=row["block"],map_expected=orig["map_version"],city=city(reg)))
    return train,dev,roster


def ho7b_approval():
    """Change 2: the signed 7b approval records stand in for the dev unblind permit; checked before any other read."""
    signed = bind(IN / "APPROVAL_RECORD_7B_SIGNED.md", HO_SHA["approval_signed"])
    draft = bind(IN / "APPROVAL_RECORD_7B_DRAFT_v3.md", HO_SHA["approval_draft"])
    return {"split": WINDOW_SIDE, "purpose": PURPOSE, "approval_signed_sha256": HO_SHA["approval_signed"],
            "approval_draft_sha256": HO_SHA["approval_draft"], "approval_paths": [str(signed), str(draft)]}


def ho7b_windows():
    """Change 1: the 4817 held-out windows of the 241 attribute file, cross-checked like the dev freeze."""
    registry = unique_index(read_csv(HO_ROOT / "inputs/list.csv", HO_SHA["list"]), lambda row: row["recording_id"])
    attributes = read_csv(IN / "window_attributes.csv", HO_SHA["attributes"])
    if not attributes or list(attributes[0]) != ["window_id", "recording_id", "vehicle_day", "city"]:
        raise ValueError("attribute file columns differ")
    amap = unique_index(attributes, lambda row: row["window_id"])
    task_b = read_csv(HO_ROOT / "task_b/dev_anchors.csv", HO_SHA["task_b"])
    verify_order(task_b)
    bmap = unique_index(task_b, anchor_key)
    cbmap = unique_index(load(HO_ROOT / "rows/rows.cbound.json", HO_SHA["task_d"])["rows"], anchor_key)
    windows = {}
    for wid, row in amap.items():
        rec, ts, track = wid.split("|")
        if track != "ego" or rec != row["recording_id"] or wid != f"{rec}|{int(ts)}|ego":
            raise ValueError("attribute window key differs from its recording")
        windows[(rec, int(ts))] = wid
    if not (set(windows) == set(cbmap) == set(bmap)) or len(windows) != HO_WINDOWS:
        raise ValueError("ho7b window universe and source anchor populations differ")
    dev = []
    for (rec, ts), wid in windows.items():
        row, orig, b, reg = amap[wid], cbmap[(rec, ts)], bmap[(rec, ts)], registry[rec]
        token, path = history_member(orig, "actual_anchor_token", "member_path")
        if (token, path) != history_member(b, "canonical_actual_anchor_token", "canonical_member_path"):
            raise ValueError("Task B anchor identity differs")
        # The held-out scene manifest was itself built from Task D (scenario_id = start_token), so the dev
        # scenario_id check becomes: the converted scene of this start token exists in the production root.
        scene = HO_ROOT / "out/scenarios" / f"sd_nuplan_v1.1_{orig['start_token']}.pkl"
        if not (row["vehicle_day"] == reg["vehicle_day"] == b["vehicle_day"] and row["city"] == reg["city"]
                and b["split"] == reg["split"] and scene.is_file()):
            raise ValueError("ho7b window key, registry or C-bound scenario differs")
        dev.append(dict(key=wid, recording=rec, day=row["vehicle_day"], timestamp=ts, token=token, db=path,
                        block="ho7b", map_expected=orig["map_version"], city=city(reg)))
    roster = {day: "ho7b" for day in sorted({r["day"] for r in dev})}
    return dev, roster


def db_root(row):
    """Change 3: window-side databases of mode ho7b come from the production root's DB root."""
    return DB_ROOT if MODE == "dev" or "mask" in row else HO_DB_ROOT


def primitives(train, dev):
    from split_check import check_split
    bind(Path(sdk.__file__),SDK_SHA)
    if MODE == "dev":
        reg = bind(IN/"CONTINUE_DB_ANCHOR_CENSUS.md",APPROVAL)
        gate = {
            "train":check_split("train",PURPOSE),
            "dev":check_split("dev",PURPOSE,{"purpose":PURPOSE,
                "phrase":f"DEV-UNBLIND:{PURPOSE}:{APPROVAL}","registration_sha256":APPROVAL,"registration_path":str(reg)}),
        }
    else:
        gate = {"train":check_split("train",PURPOSE),WINDOW_SIDE:HO_GATE}
    groups = collections.defaultdict(list)
    for r in train+dev:
        groups[(db_root(r),r["db"])].append(r)
    db_evidence = {}
    for (root, db), rows in sorted(groups.items()):
        p = root / db
        resolved = p.resolve(strict=True)
        if root not in resolved.parents or not p.is_file():
            raise ValueError(f"registered DB unavailable: {db}")
        info=p.stat()
        db_evidence[db if root == DB_ROOT else "ho7b:"+db] = {"bytes":info.st_size,"mtime_ns":info.st_mtime_ns,"anchors":len(rows)}
    membership = {
        "train_recordings":len({r["recording"] for r in train}),"dev_recordings":len({r["recording"] for r in dev}),
        "train_anchors":len(train),"dev_anchors":len(dev),"databases":len(groups),
        "list_anchor_counts":{n:sum(bool(r["mask"]&(1<<i)) for r in train) for i,n in enumerate(LISTS)},
    }
    audit = publish("ACCESS_STARTED.json", {"started_at_taipei":now(),"purpose":PURPOSE,"split_check":gate,
        "scope":membership,"approved_dispatch_sha256":APPROVAL if MODE == "dev" else HO_SHA["approval_signed"],
        "bound_input_sha256":PINS,
        "command":[sys.executable,"-I","-B","-u",str(Path(__file__).resolve()),str(RUN)]+([] if MODE == "dev" else [MODE]),
        "adapter_sha256":digest(Path(__file__)),"db_scope":str(DB_ROOT) if MODE == "dev" else [str(DB_ROOT),str(HO_DB_ROOT)],
        "db_files":db_evidence,
        "sdk_query":"get_ego_state_for_lidarpc_token_from_db (single exact historical token)",
        "sdk_frame_query":"get_sensor_token_map_name_from_db (same token)",
        "export":"EgoState.waypoint x/y at original storage precision; coordinates remain on 243",
        "fields":["safe key","source token","lidar timestamp","ego waypoint x/y","validity","registered city",
                  "linked DB map version","membership flags"],"coordinate_units":"nuPlan metric map plane, metres",
        "clock":"lidar_pc timestamp, integer microseconds on original nuPlan absolute recording clock",
        "source_verification":"Digest-pinned anchor, split, membership and SDK sources; selected DB rows witnessed in local projection",
    })
    print("DB_ACCESS_STARTED",json.dumps(audit),flush=True)

    projection = RUN / "native_waypoints_243.jsonl.gz"
    missing = collections.Counter()
    maps = collections.Counter()
    sensor = get_lidarpc_sensor_data()
    sdk_one = sdk.execute_one
    count = 0
    with projection.open("xb") as out, gzip.GzipFile(fileobj=out,mode="wb",mtime=0) as stream:
        for (root, db),rows in sorted(groups.items()):
            path = root / db
            with __import__("contextlib").closing(sqlite3.connect(path.as_uri()+"?mode=ro",uri=True)) as db_conn:
                db_conn.row_factory = sqlite3.Row
                def query_one(sql, parameters, _):
                    cur = db_conn.execute(sql,parameters)
                    try:
                        answer = cur.fetchone()
                        if answer is not None and cur.fetchone() is not None:
                            raise RuntimeError("SDK query returned multiple rows")
                        return answer
                    finally:
                        cur.close()
                sdk.execute_one = query_one
                try:
                    for r in rows:
                        source = str(path)
                        state = sdk.get_ego_state_for_lidarpc_token_from_db(source,r["token"])
                        frame = sdk.get_sensor_token_map_name_from_db(source,sensor,r["token"])
                        split = "train" if "mask" in r else WINDOW_SIDE
                        r.update(x=None,y=None,time_conflict=False,frame=None,valid=False)
                        if state is None:
                            missing[(split,"ego_pose_missing")]+=1
                        elif int(state.time_us) != r["timestamp"]:
                            r["time_conflict"] = True
                            missing[(split,"lidar_timestamp_conflict")]+=1
                        else:
                            point=state.waypoint
                            if math.isfinite(point.x) and math.isfinite(point.y):
                                r.update(x=float(point.x),y=float(point.y),valid=True)
                            else:
                                missing[(split,"nonfinite_ego_waypoint")]+=1
                        if not r["city"]:
                            missing[(split,"city_uncertified")]+=1
                        elif not frame or frame != MAPS[r["city"]] or (r["map_expected"] and frame != r["map_expected"]):
                            missing[(split,"map_frame_unavailable_or_differs")]+=1
                        else:
                            r["frame"] = frame
                        maps[(split,frame or "missing")]+=1
                        raw=(json.dumps(r,sort_keys=True,allow_nan=False,separators=(",",":"))+"\n").encode()
                        stream.write(raw)
                        count += 1
                finally:
                    sdk.execute_one = sdk_one
            actual = path.stat()
            bound = db_evidence[db if root == DB_ROOT else "ho7b:"+db]
            if (actual.st_size,actual.st_mtime_ns)!=(bound["bytes"],bound["mtime_ns"]):
                raise RuntimeError(f"DB file changed during reading: {db}")
            if count//10000 != (count-len(rows))//10000:
                print("DB_ANCHORS_READ",count,"of",len(train)+len(dev),now(),flush=True)
    receipt = publish("PROJECTION_RECEIPT.json",{"closed_at_taipei":now(),"scope":membership,
        "access_started":audit,"queried_anchors":count,"projection":{"path":str(projection),"sha256":digest(projection),
        "bytes":projection.stat().st_size},"missing_by_split":[[s,k,v] for (s,k),v in sorted(missing.items())],
        "db_map_version_counts":[[s,k,v] for (s,k),v in sorted(maps.items())],
        "db_query_binding":{"sdk":str(Path(sdk.__file__)),"sha256":SDK_SHA,
          "connection":"one read-only SQLite connection per registered DB; unchanged SDK SQL, exact token, and EgoState construction"},
    })
    print("DB_PROJECTION_CLOSED",json.dumps(receipt),flush=True)
    return receipt


def compare(a,b,distance):
    if a["city"] and b["city"] and a["city"]!=b["city"]:
        return 0
    if not a["frame"] or not b["frame"] or a["frame"]!=b["frame"]:
        return None
    if not a["valid"] or not b["valid"]:
        return None
    if math.hypot(a["x"]-b["x"],a["y"]-b["y"])>distance:
        return 0
    return None if a["time_conflict"] or b["time_conflict"] else 1


def census(train,dev,roster,receipt):
    timed=sorted((r for r in train if not r["time_conflict"]),key=lambda row:row["timestamp"])
    stamps=[r["timestamp"] for r in timed]
    untimed=[r for r in train if r["time_conflict"]]
    result, matched, all_states={}, {}, {}
    for level,(distance,dt) in LEVELS.items():
        states={}
        wins={name:[] for name in LISTS}
        support={key:set() for key in LISTS}
        crossed={key:[] for key in LISTS}
        day_states={n:{d:0 for d in roster} for n in LISTS}
        detailed={}
        for row in dev:
            ts=row["timestamp"]
            if row["time_conflict"]:
                candidates=iter(train)
            else:
                lo,hi=bisect.bisect_left(stamps,ts-dt),bisect.bisect_right(stamps,ts+dt)
                candidates=__import__("itertools").chain(timed[lo:hi],untimed)
            loose=0
            hit=0
            recordings={key:set() for key in LISTS}
            across={key:False for key in LISTS}
            for b in candidates:
                found=compare(row,b,distance)
                if found is None:
                    loose |= b["mask"]
                elif found==1:
                    hit |= b["mask"]
                    for i,name in enumerate(LISTS):
                        if b["mask"]&(1<<i):
                            recordings[name].add(b["recording"])
                            across[name] |= row["day"].split("_veh-",1)[0]!=b["day"].split("_veh-",1)[0]
            values={name:1 if hit&(1<<i) else None if loose&(1<<i) else 0 for i,name in enumerate(LISTS)}
            states[row["key"]]=values
            evidence={}
            for name,state in values.items():
                previous=day_states[name][row["day"]]
                if state==1:
                    day_states[name][row["day"]]=1
                    wins[name].append(row["key"])
                    support[name].update(recordings[name])
                    if across[name]:
                        crossed[name].append(row["key"])
                    evidence[name]={"recordings":sorted(recordings[name]),"cross_date":across[name]}
                elif state is None and previous==0:
                    day_states[name][row["day"]]=None
            if evidence:
                detailed[row["key"]]=evidence
        all_states[level]={"windows":states,"days":day_states,"hits_by_window":detailed}
        matched[level]={name:sorted(keys) for name,keys in wins.items()}
        other_out={}
        for name in LISTS:
            out={}
            for block in BLOCKS:
                ids=[row["key"] for row in dev if row["block"]==block]
                days=[day for day,b in roster.items() if b==block]
                def distribute(items):
                    counts=collections.Counter(items)
                    n=sum(counts.values())
                    names={1:"verified_hit",0:"verified_no_hit",None:"undetermined"}
                    return {"denominator":n,**{label:{"count":counts[k],"fraction":counts[k]/n}
                                  for k,label in names.items()}}
                found={rec for wid in ids for rec in detailed.get(wid,{}).get(name,{}).get("recordings",[])}
                out[block]={"windows":distribute(states[wid][name] for wid in ids),
                            "vehicle_days":distribute(day_states[name][day] for day in days),
                            "distinct_hit_train_recordings":len(found)}
            other_out[name]={"blocks":out,"distinct_hit_train_recordings":len(support[name]),
                             "cross_date_hit_windows":len(crossed[name])}
        result[level]={"limits":{"metres":distance,"microseconds":dt},"list_results":other_out}
        if MODE == "dev":
            result[level]["residual_hits"]={"X_mX":other_out["mX"]["blocks"]["X"]["windows"]["verified_hit"]["count"],
                                            "Y_mY":other_out["mY"]["blocks"]["Y"]["windows"]["verified_hit"]["count"]}
    if not all(set(matched["tight"][key])<=set(matched["wide"][key]) for key in LISTS):
        raise RuntimeError("tight verified hits are not a subset of wide")
    keys=publish("SAFE_HIT_KEYS.json",matched)
    detail=publish("SAFE_WINDOW_AND_DAY_STATES.json.gz",all_states,compress=True)
    summary=publish("CENSUS_SUMMARY.json",{"projection_receipt":receipt,"safe_hit_keys":keys,"unit_states":detail,
        "census":result,"completed_at_taipei":now()})
    print("CENSUS_DONE",json.dumps({"summary":summary,"keys":keys,"unit_states":detail}),flush=True)


started=time.perf_counter()
HO_GATE=ho7b_approval() if MODE == "ho7b" else None
train,dev,roster=input_rows()
print("REGISTERED_BINDING_READY",len(train),len(dev),now(),flush=True)
read_receipt=primitives(train,dev)
census(train,dev,roster,read_receipt)
print("CENSUS_WALL_SECONDS",round(time.perf_counter()-started,3),flush=True)
