"""Bridge a WOMD Scenario and an explicit physical roster to M2I's vector path."""
import math

import numpy as np
import torch

import utils
import utils_cython


def roadgraph(scene):
    """Use original Scenario vertices, grouped by feature, without 20k-point resampling."""
    coordinates, directions, types, identifiers = [], [], [], []
    for feature in scene.map_features:
        kind = feature.WhichOneof("feature_data")
        if kind in ("lane", "road_line", "road_edge"):
            geometry = getattr(feature, kind)
            offset = {"lane": 0, "road_line": 5, "road_edge": 14}[kind]
            code = offset + geometry.type if geometry.type else -1
            vertices = geometry.polyline
        elif kind in ("crosswalk", "speed_bump"):
            code = {"crosswalk": 18, "speed_bump": 19}[kind]
            vertices = getattr(feature, kind).polygon
        elif kind == "stop_sign":
            code = 17
            vertices = [feature.stop_sign.position]
        else:
            raise ValueError(f"Scenario feature outside M2I road type vocabulary: {kind}")
        if not len(vertices):
            continue
        points = np.array([(p.x, p.y, p.z) for p in vertices], np.float32)
        delta = np.diff(points, axis=0, prepend=points[:1])
        norm = np.linalg.norm(delta, axis=1, keepdims=True)
        direction = np.divide(delta, norm, out=np.zeros_like(delta), where=norm > 0)
        identifiers.extend([len(coordinates)] * len(points))
        types.extend([code] * len(points))
        coordinates.append(points)
        directions.append(direction)
    raw = {"xyz": np.concatenate(coordinates), "dir": np.concatenate(directions),
           "id": np.asarray(identifiers), "type": np.asarray(types),
           "valid": np.ones(len(types), dtype=np.int32)}
    fields = {"roadgraph_samples/" + k: torch.from_numpy(v) for k, v in raw.items()}
    # The pure-vector configuration does not encode traffic lights. The native
    # reader obtains these arrays unconditionally, even with that option disabled.
    for name in ("x", "y", "state", "valid", "id"):
        fields["traffic_light_state/current/" + name] = torch.empty((0,))
    return fields


class WindowHistoryCache:
    """History-only, one-window cache. Native encoders receive private copies."""
    def __init__(self, scene, actor_ids, center_id, anchor=20, horizon=60):
        assert anchor == 20 and horizon == 60 and len(actor_ids) == len(set(actor_ids))
        self.scene = scene
        self.center_id, self.anchor, self.horizon = center_id, anchor, horizon
        self.tracks = {t.id: t for t in scene.tracks}
        current = self.tracks[center_id].states[anchor]
        assert current.valid
        self.normalizer = utils.Normalizer(current.center_x, current.center_y, math.pi / 2 - current.heading)
        self.speed = math.hypot(current.velocity_x, current.velocity_y)
        self.slot = {track_id: i for i, track_id in enumerate(actor_ids)}
        self.state = np.zeros((len(actor_ids), anchor + 1, 7), np.float32)
        self.valid = np.zeros((len(actor_ids), anchor + 1), bool)
        self.types = np.asarray([self.tracks[i].object_type for i in actor_ids], np.int32)
        for i, track_id in enumerate(actor_ids):
            for j, value in enumerate(self.tracks[track_id].states[:anchor+1]):
                self.state[i, j] = (value.center_x, value.center_y, value.length, value.width,
                                    value.heading, value.velocity_x, value.velocity_y)
                self.valid[i, j] = value.valid
        self.state[:, :, :2] = utils_cython.get_normalized(self.state[:, :, :2], self.normalizer)
        for array in (self.state, self.valid, self.types):
            array.flags.writeable = False

    def take(self, scene, actor_ids, anchor, horizon):
        assert scene is self.scene and actor_ids[0] == self.center_id
        assert (anchor, horizon) == (self.anchor, self.horizon)
        slots = [self.slot[i] for i in actor_ids]
        # Advanced indexing returns independent arrays, preserving caller order.
        return self.state[slots].copy(), self.valid[slots].copy(), self.types[slots].copy()


def vector_input(scene, actor_ids, anchor, horizon, args, with_train_labels, map_fields=None, history_cache=None):
    if len(set(actor_ids)) != len(actor_ids) or not actor_ids:
        raise ValueError("the explicit actor list requires one center and distinct tracks")
    if history_cache is None:
        tracks = {track.id: track for track in scene.tracks}
        center = tracks[actor_ids[0]]
        current = center.states[anchor]
        if not current.valid or anchor != 20 or horizon != 60:
            raise ValueError("invalid center or insufficient history at the supplied anchor")
        normalizer = utils.Normalizer(current.center_x, current.center_y, math.pi / 2 - current.heading)
        state = np.zeros((len(actor_ids), anchor + 1, 7), np.float32)
        valid = np.zeros((len(actor_ids), anchor + 1), bool)
        for i, track_id in enumerate(actor_ids):
            for j, value in enumerate(tracks[track_id].states[:anchor+1]):
                state[i, j] = (value.center_x, value.center_y, value.length, value.width,
                               value.heading, value.velocity_x, value.velocity_y)
                valid[i, j] = value.valid
        state[:, :, :2] = utils_cython.get_normalized(state[:, :, :2], normalizer)
        types = np.asarray([tracks[i].object_type for i in actor_ids], np.int32)
    else:
        assert not with_train_labels
        state, valid, types = history_cache.take(scene, actor_ids, anchor, horizon)
        tracks = history_cache.tracks
        center = tracks[actor_ids[0]]
        current = center.states[anchor]
        normalizer = history_cache.normalizer
    actors, spans, _ = utils_cython.get_agents(state, valid, types, False, args)
    if map_fields is None:
        map_fields = roadgraph(scene)
    else:
        # The M2I kernel normalizes xyz in-place. Keep one world-frame map per scene.
        map_fields = dict(map_fields)
        map_fields["roadgraph_samples/xyz"] = map_fields["roadgraph_samples/xyz"].clone()
    roads, road_spans, goals, _ = utils_cython.get_roads(map_fields, normalizer, args)
    matrix = np.concatenate((actors, roads))
    all_spans = np.concatenate((spans, road_spans + len(actors)))
    result = dict(matrix=matrix, polyline_spans=[slice(int(a), int(b)) for a, b in all_spans],
                  map_start_polyline_idx=len(spans), goals_2D=goals, normalizer=normalizer,
                  speed=math.hypot(current.velocity_x, current.velocity_y) if history_cache is None else history_cache.speed)
    labels = np.zeros((horizon, 2), np.float32)
    labels_valid = np.zeros(horizon, bool)
    if with_train_labels:
        future = center.states[anchor+1:anchor+horizon+1]
        if len(future) != horizon:
            raise ValueError("requested labels extend beyond the Scenario")
        labels_valid = np.asarray([s.valid for s in future])
        if not labels_valid[-1]:
            raise ValueError("native goal-conditioned training requires a valid endpoint")
        xy = np.asarray([[(s.center_x, s.center_y) for s in future]], np.float32)
        labels[:] = utils_cython.get_normalized(xy, normalizer)[0]
        labels[~labels_valid] = 0
        result["goals_2D_labels"] = int(np.argmin(utils.get_dis(goals, labels[-1])))
    # The native decoder requests these fields even in an inference-only forward.
    result.update(labels=labels, labels_is_valid=labels_valid)
    return result
