"""R03 nuPlan backend with cross-shard input and target capabilities separated.

Uses the captured nuPlan 1.2.2 token-query API and the reviewed v2 processor
that corrects identity alignment and missing-frame selection. No NuplanDataset.
Only the separately authorized D0/V0 target capability reads future ego poses.
"""
from __future__ import annotations

import json
import math
import sqlite3
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from formal_data_boundary_v2 import BoundaryError, read_verified, require
from formal_nuplan_sql_v2 import readonly_queries
from formal_nuplan_processor_v2 import make_processor

def input_metadata_valid(anchor, history):
    """Lidar anchor is the declared time; no associated pose may be in its future."""
    if len(history) != 20:
        return False
    timestamp = anchor["timestamp_us"]
    if not timestamp - 150000 <= anchor["pose_timestamp_us"] <= timestamp:
        return False
    if not all(timestamp - 2000000 <= row["timestamp_us"] < timestamp
               and timestamp - 2000000 <= row["pose_timestamp_us"] < timestamp for row in history):
        return False
    poses = [row["pose_timestamp_us"] for row in history] + [anchor["pose_timestamp_us"]]
    return all(0 < right - left <= 150000 for left, right in zip(poses, poses[1:]))


class InputScenario:
    """Only current/history methods are available to the original processor."""

    def __init__(self, current, ego, history_ego, history_tracks, timestamps):
        self.current, self.ego = current, ego
        self.history_ego, self.history_tracks, self.timestamps = history_ego, history_tracks, timestamps
        self.map_api = current.map_api

    def get_number_of_iterations(self):
        return 1

    def get_ego_state_at_iteration(self, iteration):
        require(iteration == 0, "input scenario has only its anchor")
        return self.ego

    def get_route_roadblock_ids(self):
        return self.current.get_route_roadblock_ids()

    def get_traffic_light_status_at_iteration(self, iteration):
        require(iteration == 0, "traffic lights must be at anchor")
        return self.current.get_traffic_light_status_at_iteration(0)

    def _history(self, iteration, time_horizon, num_samples, values):
        require(iteration == 0 and time_horizon == 2.0 and num_samples == 20,
                "only the registered past window is available")
        return iter(values)

    def get_ego_past_trajectory(self, iteration, time_horizon, num_samples):
        return self._history(iteration, time_horizon, num_samples, self.history_ego)

    def get_past_tracked_objects(self, iteration, time_horizon, num_samples):
        return self._history(iteration, time_horizon, num_samples, self.history_tracks)

    def get_past_timestamps(self, iteration, time_horizon, num_samples):
        return self._history(iteration, time_horizon, num_samples, self.timestamps)


def input_arrays(processor_class, scenario, presence):
    processor = processor_class(scenario, iteration=0)
    agents = np.asarray(processor.collect_agents(), dtype=np.float32)
    matrix = np.asarray(processor.get_map_features(), dtype=np.float32)
    require(agents.ndim == 3 and agents.shape[1:] == (20, 9), "processor agent shape differs")
    require(matrix.ndim == 3 and matrix.shape[1:] == (20, 32), "processor map shape differs")
    tokens = processor.agent_tokens
    require(len(tokens) == len(agents) and tokens[0] == "ego", "agent alignment is invalid")
    masks = np.ones(agents.shape[:2], dtype=bool)
    for index, token in enumerate(tokens[1:], 1):
        masks[index] = [token in frame for frame in presence]
    # Contract section 4: identity is audit-only; invalid values must not enter X.
    agents[~masks] = 0
    agents[1:, :, 4] = 0
    return agents, matrix, masks, np.ones(matrix.shape[:2], dtype=bool)


class NuPlanInputs:
    """Runtime input capability; no target or future methods are exposed."""

    def __init__(self, scope, processor_class, map_factory=None):
        self.scope, self.processor_class = scope, processor_class
        self.maps = {}
        if map_factory is None:
            maps_db = ReadonlyVectorMaps(scope)
            for location in scope.request["map_files"]:
                maps_db._path(location)
            self.map_factory = lambda approved_scope, location: readonly_map(approved_scope, location, maps_db)
        else:
            self.map_factory = map_factory

    def timeline(self, parent):
        require(parent in self.scope.parents, "parent outside approved scope")
        merged = {}
        for item in self.scope.db_files:
            if item["parent_log"] != parent:
                continue
            path = self.scope.check_db(item)
            connection = sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)
            try:
                logs = connection.execute("SELECT logfile FROM log LIMIT 2").fetchall()
                require(len(logs) == 1 and (logs[0][0] == parent or logs[0][0].startswith(parent + "_")),
                        "DB log identity differs from frozen parent")
                cursor = connection.execute("SELECT lp.timestamp, ep.timestamp, hex(lp.token) "
                                            "FROM lidar_pc lp JOIN ego_pose ep ON lp.ego_pose_token=ep.token "
                                            "ORDER BY lp.timestamp, lp.token")
                for timestamp, pose_timestamp, token in cursor:
                    require(type(timestamp) is int and type(pose_timestamp) is int, "invalid pose timestamps")
                    frame = {"timestamp_us": timestamp, "pose_timestamp_us": pose_timestamp,
                             "token": token.lower(), "db": item}
                    if timestamp in merged:
                        require(merged[timestamp]["token"] == frame["token"]
                                and merged[timestamp]["pose_timestamp_us"] == pose_timestamp,
                                "conflicting duplicate timestamp across shards")
                    else:
                        merged[timestamp] = frame
            finally:
                connection.close()
            self.scope.check_db(item)
        return [merged[key] for key in sorted(merged)]

    def read_inputs(self, anchor, history):
        require(input_metadata_valid(anchor, history), "associated current/history pose is outside the permitted past")
        from nuplan.common.actor_state.state_representation import TimePoint
        from nuplan.common.actor_state.tracked_objects import TrackedObjects
        from nuplan.planning.simulation.observation.observation_type import DetectionsTracks
        queries = readonly_queries()
        require(len(history) == 20 and all(row["timestamp_us"] < anchor["timestamp_us"] for row in history),
                "input capability rejects future/current history rows")
        ego_states, tracks, presence = [], [], []
        for frame in history:
            path = self.scope.check_db(frame["db"])
            ego_states.append(queries.get_ego_state_for_lidarpc_token_from_db(str(path), frame["token"]))
            objects = list(queries.get_tracked_objects_for_lidarpc_token_from_db(str(path), frame["token"]))
            objects.sort(key=lambda obj: obj.track_token)
            presence.append({obj.track_token for obj in objects})
            tracks.append(DetectionsTracks(TrackedObjects(objects)))
        path = self.scope.check_db(anchor["db"])
        ego = queries.get_ego_state_for_lidarpc_token_from_db(str(path), anchor["token"])
        map_name = anchor["db"]["map_name"]
        if map_name not in self.maps:
            self.maps[map_name] = self.map_factory(self.scope, map_name)
        current = SimpleNamespace(map_api=self.maps[map_name],
                                  get_route_roadblock_ids=lambda: queries.get_roadblock_ids_for_lidarpc_token_from_db(str(path), anchor["token"]),
                                  get_traffic_light_status_at_iteration=lambda iteration:
                                  queries.get_traffic_light_status_for_lidarpc_token_from_db(str(path), anchor["token"]))
        scenario = InputScenario(current, ego, ego_states, tracks,
                                 [TimePoint(row["timestamp_us"]) for row in history])
        arrays = input_arrays(self.processor_class, scenario, presence)
        return arrays + ([ego.rear_axle.x, ego.rear_axle.y, ego.rear_axle.heading],)


class ReadonlyVectorMaps:
    """The vector part of IMapsDB; no blob store, download, locks or disk cache."""

    def __init__(self, scope):
        self.scope = scope
        entry = scope.request["map_metadata"]
        self.metadata = json.loads(read_verified(entry["path"], entry["sha256"]))

    def _path(self, location):
        self.scope.check_live()
        row = self.scope.request["map_files"].get(location)
        require(row is not None, "map location outside the approved vector-map whitelist")
        path = Path(row["path"])
        require(path.is_absolute() and path.suffix == ".gpkg", "map must be an explicit existing local GPKG")
        info = path.stat()
        require(info.st_size == row["size_bytes"] and info.st_mtime_ns == row["mtime_ns"], "map size/mtime changed")
        require(self.metadata[location]["version"] == row["version"], "map version differs")
        return str(path)

    def get_map_version(self):
        return self.scope.request["map_version"]

    def get_version(self, location):
        return str(self.metadata[location]["version"])

    def load_layer(self, location, layer_name):
        raise BoundaryError("raster/disk-cache map access is outside the approved vector-input scope")

    def vector_layer_names(self, location):
        import pyogrio
        return pyogrio.list_layers(self._path(location))

    def load_vector_layer(self, location, layer_name):
        import pyogrio
        path = self._path(location)
        meta = pyogrio.read_dataframe(path, layer="meta")
        projection = meta[meta["key"] == "projectedCoordSystem"]["value"].iloc[0]
        values = pyogrio.read_dataframe(path, layer=layer_name, fid_as_index=True).to_crs(projection)
        values.index = values.index.map(str)
        values["fid"] = values.index
        self._path(location)
        return values


def readonly_map(scope, location, maps):
    from nuplan.common.maps.nuplan_map.nuplan_map import NuPlanMap
    maps._path(location)
    return NuPlanMap(maps, location)


class NuPlanTargets:
    """D0/V0-only target capability; cannot be constructed for A or B."""

    def __init__(self, scope):
        require(scope.role in {"D0", "V0"}, "no target capability for A/B")
        self.scope = scope

    def read_targets(self, anchor, future, pose):
        require(self.scope.role in {"D0", "V0"}, "target capability requires D0/V0")
        require(all(row["pose_timestamp_us"] > anchor["timestamp_us"] for row in future),
                "target pose metadata is not strictly after the anchor")
        queries = readonly_queries()
        require(len(future) == 30 and all(row["timestamp_us"] > anchor["timestamp_us"] for row in future),
                "target window differs")
        rotation = -pose[2] + math.pi / 2.0
        matrix = np.array([[math.cos(rotation), -math.sin(rotation)],
                           [math.sin(rotation), math.cos(rotation)]])
        values = []
        for frame in future:
            path = self.scope.check_db(frame["db"])
            state = queries.get_ego_state_for_lidarpc_token_from_db(str(path), frame["token"])
            values.append(matrix @ np.array([state.rear_axle.x - pose[0], state.rear_axle.y - pose[1]]))
        return np.asarray(values, dtype=np.float32)
