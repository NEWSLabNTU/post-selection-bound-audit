"""Execute the single reviewed MINI_ENGINEERING alignment action after approval."""
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import sysconfig
import time

HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
BASE = HERE.parents[1]
TOOLS = HANDOFF / "tools"
ADAPTER = HERE.with_name("PUBLIC_BACKBONE_20261118_V1")
DEVKIT = Path("/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit")
POLICY = HANDOFF / "config/execution_policy.json"
AUTHORIZATION = "public_backbone_mini_alignment_20261118"
OUTPUT = HERE / "MINI_ATTEMPT1"
ROSTER = (
    (1620859181200966, "f1e6b1ad0da5843771943497aea0f255fb3b1faa4ce41dfbea4ec3b1607115d1"),
    (1620859186200035, "39c13db6a991146ee9b4961bfe5dd5de4a39cf7ba46772527c0d0b775ee6dfbf"),
    (1620859191200503, "76279eaf541bd4cd58dd4c5d69aede02958099330661a60b4c7e3f7d18d13ca1"),
)
PARENT = "2021.05.12.22.28.35_veh-35"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verified(path, expected):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected, f"SHA-256 mismatch: {path.name}")
    return data


def authorization(request_sha):
    entry = json.loads(POLICY.read_bytes()).get(AUTHORIZATION, {})
    require(entry.get("authorized") is True and entry.get("request_sha256") == request_sha,
            "exact mini action requires approval in live policy")
    expires = datetime.fromisoformat(entry.get("expires_at", ""))
    require(expires.tzinfo is not None and datetime.now(timezone.utc) < expires, "mini action expired")
    return entry


def load_controls(request_path, request_sha):
    entry = authorization(request_sha)
    request = json.loads(verified(request_path, request_sha))
    require(request["schema"] == "skillformer_public_backbone_mini_alignment_v1", "wrong request schema")
    for directory, key in ((HERE, "action_code"), (TOOLS, "r03_code"), (ADAPTER, "adapter_code")):
        for name, sha in request[key].items():
            require(Path(name).name == name, "code binding name must be relative basename")
            verified(directory / name, sha)
    verified(DEVKIT / "nuplan/database/nuplan_db/nuplan_scenario_queries.py", request["nuplan_query_sha256"])
    exposure = verified(BASE / "preflight/history_exposure.json", request["exposure_sha256"])
    parents = verified(BASE / "roles/role_allocation_run03/parents.csv", request["parents_sha256"])
    legacy = json.loads(verified(BASE / "mini_compat/REQUEST_20261029_01.json", request["legacy_request_sha256"]))
    summary = json.loads(verified(BASE / "mini_compat/RUN_20261029_01/summary.json", request["legacy_summary_sha256"]))
    require(tuple((row["anchor_timestamp_us"], row["record_id"]) for row in summary["records"]) == ROSTER,
            "legacy summary roster differs")
    require(legacy["parent_log"] == PARENT and summary["parent_log"] == PARENT
            and len(legacy["db_files"]) == 1 and len(legacy["map_files"]) == 1, "legacy source scope differs")
    return legacy, exposure, parents, entry["expires_at"]


def select_frames(connection):
    from formal_time_grid_v3 import STEP_US, TOLERANCE_US, sample_grid, validate_times

    logs = connection.execute("SELECT logfile FROM log LIMIT 2").fetchall()
    require(len(logs) == 1 and (logs[0][0] == PARENT or logs[0][0].startswith(PARENT + "_")),
            "DB log identity differs")
    windows = []
    previous_end = None
    for anchor_us, record_id in ROSTER:
        # Only lidar/pose timestamps and lidar tokens in the three sampling envelopes.
        rows = connection.execute(
            "SELECT lp.timestamp, ep.timestamp, hex(lp.token) "
            "FROM lidar_pc lp JOIN ego_pose ep ON lp.ego_pose_token=ep.token "
            "WHERE lp.timestamp BETWEEN ? AND ? LIMIT 1025",
            (anchor_us - 20 * STEP_US - TOLERANCE_US, anchor_us + 30 * STEP_US + TOLERANCE_US),
        ).fetchall()
        require(0 < len(rows) <= 1024, "sampling envelope exceeded its metadata row bound")
        frames = sorted(
            (dict(timestamp_us=ts, pose_timestamp_us=pose, token=token.lower()) for ts, pose, token in rows),
            key=lambda frame: frame["timestamp_us"],
        )
        require(len({row["timestamp_us"] for row in frames}) == len(frames)
                and all(re.fullmatch(r"[0-9a-f]+", row["token"]) and len(row["token"]) % 2 == 0 for row in frames),
                "duplicate timeline times or malformed lidar token")
        anchor = next((row for row in frames if row["timestamp_us"] == anchor_us), None)
        require(anchor is not None, f"{anchor_us}: approved anchor absent")
        history = sample_grid(frames, (anchor_us + i * STEP_US for i in range(-20, 0)))
        future = sample_grid(frames, (anchor_us + i * STEP_US for i in range(1, 31)))
        reason = validate_times(anchor, history or [], future or [], previous_end)
        require(reason is None, f"{anchor_us}: {reason}")
        previous_end = future[-1]["pose_timestamp_us"]
        windows.append((record_id, anchor, history, future))
    tokens = [frame["token"] for _, _, _, future in windows for frame in future]
    require(len(tokens) == len(set(tokens)) == 90, "future lidar selection differs from 90 unique frames")
    return windows


def project_targets(connection, future, pose, check, reads):
    import numpy as np

    # Match NuPlanTargets.read_targets in formal_nuplan_source_v3.py.
    rotation = -pose[2] + math.pi / 2.0
    matrix = np.array([[math.cos(rotation), -math.sin(rotation)],
                       [math.sin(rotation), math.cos(rotation)]])
    xy = []
    for frame in future:
        check()
        row = connection.execute(
            "SELECT ep.x, ep.y FROM lidar_pc lp JOIN ego_pose ep ON lp.ego_pose_token=ep.token "
            "WHERE lp.token=? AND lp.timestamp=? AND ep.timestamp=? LIMIT 1",
            (bytes.fromhex(frame["token"]), frame["timestamp_us"], frame["pose_timestamp_us"]),
        ).fetchone()
        require(row is not None, "selected future lidar/pose identity changed")
        reads.append(frame["token"])
        x, y = row
        require(math.isfinite(x) and math.isfinite(y), "selected future XY is nonfinite")
        xy.append(matrix @ np.array([x - pose[0], y - pose[1]]))
    return np.asarray(xy, dtype=np.float32)


def verify_model_view(row, ref):
    import numpy as np
    from scene_converter import OBSERVATIONS, pack_inputs

    for q in OBSERVATIONS:
        ego, agents, roads = pack_inputs([row], q)
        expected_ego = np.column_stack((ref["agents"][0, :, :2], ref["agent_valid_mask"][0]))
        require(ego[0].tobytes() == expected_ego.tobytes(), "ego model input bytes differ")
        expected_agents = np.zeros((20, 19 if q == "full" else 0, 3), dtype=np.float32)
        expected_roads = np.zeros((60 if q != "ego_only" else 0, 20, 3), dtype=np.float32)
        if q == "full":
            for index, mask in enumerate(ref["agent_valid_mask"][1:]):
                expected_agents[mask, index, :2] = ref["agents"][index + 1, mask, :2]
                expected_agents[mask, index, 2] = 1
        if q != "ego_only":
            for index, mask in enumerate(ref["map_valid_mask"]):
                expected_roads[index, mask, :2] = ref["matrix"][index, mask, :][:, [-1, -2]]
                expected_roads[index, mask, 2] = 1
        require(agents[0].tobytes() == expected_agents.tobytes(), "neighbor model input bytes differ")
        require(roads[0].tobytes() == expected_roads.tobytes(), "map model input bytes differ")


def run(request_sha, legacy, exposure, parents, expires_at, deadline):
    from formal_data_boundary_v3 import Scope, canonical
    from formal_data_extract_v3 import input_row
    from formal_data_load_v3 import validate_input_record
    from formal_data_store_v5 import pack_inputs, pack_targets, unpack_input, unpack_target
    from formal_nuplan_source_v3 import NuPlanInputs, make_processor
    from formal_nuplan_sql_v3 import connect_readonly
    from mini_compat_driver_v2 import eligible_parents, validate_db
    from scene_converter import convert_scene, verify_alignment

    def check():
        require(time.monotonic() < deadline, "mini action deadline")
        authorization(request_sha)

    eligible = eligible_parents(json.loads(exposure), parents)
    require(bool(eligible) and eligible[0] == PARENT, "mini parent is no longer eligible")
    check()
    item = legacy["db_files"][0]
    validate_db(item, PARENT, legacy["map_files"])
    scope = Scope("MINI_ENGINEERING", (PARENT,), (item,), legacy, {}, expires_at)
    # Claim the sole attempt before opening any DB or map.
    OUTPUT.mkdir()
    reads = []
    summary = dict(status="FAILED", scope="MINI_ENGINEERING", action_sha256=request_sha,
                   parent_log=PARENT, records=[], future_xy_reads=0)
    try:
        check()
        with closing(connect_readonly(scope.check_db(item))) as connection:
            windows = select_frames(connection)
            selection = [{"record_id": rid, "anchor_timestamp_us": anchor["timestamp_us"],
                          "future_lidar_timestamps_us": [f["timestamp_us"] for f in future],
                          "future_pose_timestamps_us": [f["pose_timestamp_us"] for f in future]}
                         for rid, anchor, _, future in windows]
            (OUTPUT / "future_selection.json").write_bytes(canonical(selection))
            inputs = NuPlanInputs(scope, make_processor(legacy))
            raw_pairs = []
            for record_id, anchor, history, future in windows:
                check()
                anchor["db"] = item
                for frame in history:
                    frame["db"] = item
                row = input_row(PARENT, anchor, history, inputs.read_inputs(anchor, history))
                require(row["record_id"] == record_id, "R03 record ID differs from the approved roster")
                scope.check_db(item)
                xy = project_targets(connection, future, row["ego_global_pose"], check, reads)
                target = {"record_id": record_id, "xy": xy.tolist(),
                          "lidar_timestamps_us": [f["timestamp_us"] for f in future],
                          "pose_timestamps_us": [f["pose_timestamp_us"] for f in future]}
                raw_pairs.append((row, target))
        input_store = pack_inputs([validate_input_record(row, {PARENT}) for row, _ in raw_pairs])
        target_store = pack_targets([target for _, target in raw_pairs])
        references = [(unpack_input(input_store, i, PARENT), unpack_target(target_store, i))
                      for i in range(len(ROSTER))]
        scenes = [convert_scene(row, target, allowed_parents={PARENT}) for row, target in raw_pairs]
        verify_alignment(scenes, references)
        for scene, (row, target) in zip(scenes, references):
            verify_model_view(scene.input_row, row)
            sha = hashlib.sha256(target["xy"].tobytes()).hexdigest()
            summary["records"].append({"record_id": row["record_id"], "y_sha256": sha, "q_views_verified": 3})
        require(len(reads) == 90, "future read count differs")
        scope.check_db(item)
        check()
        summary.update(status="PASS", future_xy_reads=len(reads), confirmatory_eligible=False)
        partial = OUTPUT / "summary.json.partial"
        partial.write_bytes(canonical(summary))
        partial.rename(OUTPUT / "summary.json")
    except BaseException as error:
        summary.update(status="FAILED", future_xy_reads=len(reads), error=f"{type(error).__name__}: {error}")
        (OUTPUT / "failure.json").write_bytes(canonical(summary))
        raise


def main():
    require(len(sys.argv) == 2 and re.fullmatch(r"[0-9a-f]{64}", sys.argv[1]), "supply the approved action SHA-256")
    request_sha = sys.argv[1]
    started = time.monotonic()
    legacy, exposure, parents, expires_at = load_controls(HERE / "MINI_ACTION.json", request_sha)
    sys.path[:0] = [str(TOOLS), str(ADAPTER), str(DEVKIT), sysconfig.get_path("purelib")]
    run(request_sha, legacy, exposure, parents, expires_at, started + 595)


if __name__ == "__main__":
    main()
