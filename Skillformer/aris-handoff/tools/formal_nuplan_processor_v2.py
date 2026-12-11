"""R03 v2 input processor: preserve lane identity and presence before truncation.

Contract sections 4/6 and review 047: use only current/history capabilities.
Reuses hashed interpolation and ego-feature mathematics, never the legacy
dataset constructor or build_mapping/future methods. Route/crosswalk-specific
features are not implemented; the inherited matrix contains lanes/connectors.
The old 100-track pre-cap is removed so all observed candidates are ranked
before the registered 19-neighbor truncation.
"""
from __future__ import annotations

import ast
import math

import numpy as np

from formal_data_boundary_v2 import read_verified, require


EXPECTED_CONFIG = {
    "PAST_TIME_HORIZON": 2.0, "NUM_PAST_POSES": 20, "FUTURE_TIME_HORIZON": 3.0,
    "NUM_FUTURE_POSES": 30, "NUM_AGENTS": 20, "LANE_NUM": 60,
    "ROUTE_LANES_NUM": 10, "CROSSWALKS_NUM": 5, "QUERY_RADIUS": 100,
    "GRAPH_HIDDEN_SIZE": 32, "DISCRETE_SIZE": 10, "USE_HISTORY": False,
    "LANE_POINTS_NUM": 41, "ROUTE_LANES_POINTS_NUM": 51, "CROSSWALKS_POINTS_NUM": 31,
}
HELPERS = frozenset({"interpolate_polyline", "wrap_angle", "sampled_tracked_ego_to_tensor"})


def _load_dependencies():
    import torch
    from nuplan.common.actor_state.state_representation import Point2D
    from nuplan.common.actor_state.tracked_objects_types import TrackedObjectType
    from nuplan.common.maps.maps_datatypes import SemanticMapLayer
    from nuplan.planning.training.preprocessing.feature_builders.vector_builder_utils import (
        LaneSegmentLaneIDs, get_traffic_light_encoding,
    )
    return {"torch": torch, "Point2D": Point2D, "TrackedObjectType": TrackedObjectType,
            "SemanticMapLayer": SemanticMapLayer, "LaneSegmentLaneIDs": LaneSegmentLaneIDs,
            "get_traffic_light_encoding": get_traffic_light_encoding}


def _compile_helpers(source, namespace, filename):
    tree = ast.parse(source, filename=filename)
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in HELPERS]
    require(len(nodes) == len(HELPERS) and {node.name for node in nodes} == HELPERS,
            "required numeric source helper is missing or duplicated")
    tree.body = [ast.ImportFrom(module="__future__", names=[ast.alias(name="annotations")], level=0)] + nodes
    ast.fix_missing_locations(tree)
    exec(compile(tree, filename, "exec"), namespace)


def make_processor(request):
    """Bind only explicit, hashed source controls to an input-only processor."""
    sources = request["processor_sources"]
    require(set(sources) == {"wf_dataset", "utils"}, "two explicit processor sources are required")
    raw = {key: read_verified(value["path"], value["sha256"]) for key, value in sources.items()}
    config = request["processor_config"]
    require(all(config.get(key) == value for key, value in EXPECTED_CONFIG.items()),
            "registered input configuration differs")
    namespace = {"np": np, "math": math, **_load_dependencies()}
    _compile_helpers(raw["utils"], namespace, sources["utils"]["path"])
    # wf_dataset is authenticated provenance only: its class also exposes future.
    return _processor_type(namespace, config)


def _processor_type(namespace, config):
    class InputProcessor:
        """Expose current/history numeric features, without any future method."""

        def __init__(self, scenario, iteration=0):
            require(iteration == 0 and scenario.get_number_of_iterations() == 1,
                    "input processor requires its single approved anchor")
            self.scenario, self.iteration = scenario, iteration
            self.agent_tokens = []

        def collect_agents(self):
            return _agents(self, namespace, config)

        def get_map_features(self):
            return _map_features(self, namespace, config)

    return InputProcessor


def _agents(processor, ns, config):
    """Use actual presence before minimum-distance ordering and the 19-agent cap."""
    scenario = processor.scenario
    ego = scenario.get_ego_state_at_iteration(0)
    x, y, heading = ego.rear_axle.x, ego.rear_axle.y, ego.rear_axle.heading
    rotation = -heading + math.pi / 2.0
    kwargs = {"iteration": 0, "time_horizon": 2.0, "num_samples": 20}
    detections = list(scenario.get_past_tracked_objects(**kwargs))
    history_ego = list(scenario.get_ego_past_trajectory(**kwargs))
    times = list(scenario.get_past_timestamps(**kwargs))
    require(len(detections) == len(history_ego) == len(times) == 20, "history is not 20 samples")
    allowed = (ns["TrackedObjectType"].PEDESTRIAN, ns["TrackedObjectType"].VEHICLE,
               ns["TrackedObjectType"].BICYCLE)
    tracks = {}
    presence = {}
    c, s = math.cos(rotation), math.sin(rotation)
    rotate = np.array([[c, -s], [s, c]])
    elapsed = [t.time_s - times[0].time_s for t in times]
    for frame_index, detection in enumerate(detections):
        frame_tokens = set()
        for obj in detection.tracked_objects.tracked_objects:
            if obj.tracked_object_type not in allowed:
                continue
            token = obj.track_token
            require(token not in frame_tokens, "duplicate track identity within a history frame")
            frame_tokens.add(token)
            if token not in tracks:
                tracks[token] = np.zeros((20, 9), dtype=np.float32)
                presence[token] = np.zeros(20, dtype=bool)
            row = tracks[token][frame_index]
            row[:2] = rotate @ np.array([obj.center.x - x, obj.center.y - y])
            row[2] = ns["wrap_angle"](obj.center.heading + rotation)
            row[3] = math.hypot(obj.velocity.x, obj.velocity.y)
            # Contract section 4: track identity is audit metadata, never a feature.
            row[4] = 0.0
            row[5:8] = [obj.tracked_object_type == kind for kind in allowed]
            row[8] = elapsed[frame_index]
            presence[token][frame_index] = True
    eligible = []
    for token, values in tracks.items():
        mask = presence[token]
        # Preserve the source's endpoint eligibility, using observed timestamps.
        if not (mask[0] and mask[-1] and elapsed[0] < 0.5 and elapsed[-1] >= 1.8):
            continue
        distances = np.sum(values[mask, :2].astype(np.float64) ** 2, axis=1)
        require(np.isfinite(values).all(), "non-finite neighbor input")
        eligible.append((float(distances.min()), token))
    eligible.sort(key=lambda row: (row[0], row[1]))
    selected = [token for _, token in eligible[:config["NUM_AGENTS"] - 1]]
    ego_values = np.asarray(ns["sampled_tracked_ego_to_tensor"](
        history_ego, rotation, x, y, isPast=True, past_timestamps=times), dtype=np.float32)
    require(ego_values.shape == (20, 9) and np.isfinite(ego_values).all(), "invalid ego features")
    processor.agent_tokens = ["ego"] + selected
    return np.stack([ego_values] + [tracks[token] for token in selected])


def _lane_records(map_api, point, rotation, traffic, ns):
    """Attach TLS to the same object IDs before sorting any geometric features."""
    layers = ns["SemanticMapLayer"]
    objects = map_api.get_proximal_map_objects(point, 100, [layers.LANE, layers.LANE_CONNECTOR])
    lanes = list(objects[layers.LANE]) + list(objects[layers.LANE_CONNECTOR])
    ids = [str(lane.id) for lane in lanes]
    require(len(set(ids)) == len(ids), "duplicate lane identity")
    if not lanes:
        return []
    tls = np.asarray(ns["get_traffic_light_encoding"](
        ns["LaneSegmentLaneIDs"](ids), list(traffic)).to_vector(), dtype=np.float32)
    require(tls.shape == (len(lanes), 4), "traffic-light encoding shape differs")
    c, s = math.cos(rotation), math.sin(rotation)
    rotate = np.array([[c, -s], [s, c]])
    origin = np.array([point.x, point.y], dtype=np.float64)
    records = []
    for lane, lane_id, light in zip(lanes, ids, tls):
        polylines = []
        for path in (lane.baseline_path, lane.left_boundary, lane.right_boundary):
            # The inherited interpolation is XY geometry; StateSE2.array also has heading.
            xy = np.array([[node.x, node.y] for node in path.discrete_path], dtype=np.float64)
            require(len(xy) >= 2 and np.isfinite(xy).all(), "invalid lane polyline")
            require(np.linalg.norm(np.diff(xy, axis=0), axis=1).sum() > 0, "zero-length lane polyline")
            sampled = ns["interpolate_polyline"](xy, 21)
            polylines.append((rotate @ (sampled - origin).T).T)
        center, left, right = polylines
        distance = float(np.min(np.sum(center ** 2, axis=1)))
        records.append((distance, lane_id, center, left, right, light))
    records.sort(key=lambda row: (row[0], row[1]))
    return records


def _map_features(processor, ns, config):
    scenario = processor.scenario
    ego = scenario.get_ego_state_at_iteration(0)
    point = ns["Point2D"](ego.rear_axle.x, ego.rear_axle.y)
    rotation = -ego.rear_axle.heading + math.pi / 2.0
    traffic = scenario.get_traffic_light_status_at_iteration(0)
    records = _lane_records(scenario.map_api, point, rotation, traffic, ns)[:config["LANE_NUM"]]
    matrix = np.zeros((len(records), 20, 32), dtype=np.float32)
    for lane_index, (_, _, center, left, right, light) in enumerate(records):
        for step in range(1, 21):
            vector = matrix[lane_index, step - 1]
            before, current = center[step - 1], center[step]
            previous = center[step - 2] if step >= 2 else 2 * before - current
            vector[-1], vector[-2] = before
            vector[-3], vector[-4] = current
            vector[-5], vector[-6], vector[-7] = 1.0, step, lane_index
            vector[-8], vector[-9], vector[-10], vector[-11] = light
            vector[-12], vector[-13] = left[step]
            vector[-14], vector[-15] = right[step]
            vector[-17], vector[-18] = previous
    require(np.isfinite(matrix).all(), "non-finite map input")
    return matrix
