"""Stand-in for the DenseTNT bridge (local test only). It has the calls and fields the entry and its checks use:
vector_input, roadgraph, utils_cython.get_agents and get_normalized, and the same casts (float32 world xy first)."""
import types
import numpy as np


class Normalizer:
    def __init__(self, x, y, yaw):
        self.x, self.y, self.yaw = x, y, yaw


def _get_normalized(xy, norm):
    c, s = np.cos(norm.yaw), np.sin(norm.yaw)
    d = np.asarray(xy, np.float32) - np.float32([norm.x, norm.y])
    return np.stack([d[..., 0] * np.float32(c) - d[..., 1] * np.float32(s), d[..., 0] * np.float32(s) + d[..., 1] * np.float32(c)], -1).astype(np.float32)


def _get_agents(states, valid, types_, *rest):
    n = len(states)
    vec = np.concatenate([states[:, 1:] * valid[:, 1:, None], ], axis=1).reshape(n * 20, 7).astype(np.float32)
    return vec, np.asarray([[20 * i, 20 * (i + 1)] for i in range(n)])


utils_cython = types.SimpleNamespace(get_agents=_get_agents, get_normalized=_get_normalized)


def roadgraph(scene):
    return np.asarray(scene.map, np.float32)


def vector_input(scene, roster, history, future, args, training, worldmap):
    tracks = {t.id: t for t in scene.tracks}
    raw = np.asarray([[(v.center_x, v.center_y, v.length, v.width, v.heading, v.velocity_x, v.velocity_y)
                       for v in tracks[i].states[:21]] for i in roster], np.float32)
    valid = np.asarray([[v.valid for v in tracks[i].states[:21]] for i in roster])
    kinds = np.asarray([tracks[i].object_type for i in roster])
    ego = raw[0, 20]
    norm = Normalizer(float(ego[0]), float(ego[1]), float(-ego[4]))
    states = raw.copy()
    states[:, :, :2] = utils_cython.get_normalized(raw[:, :, :2], norm)
    vec, spans = utils_cython.get_agents(states, valid, kinds)
    road = worldmap.copy()
    matrix = np.concatenate([vec, road]).astype(np.float32)
    poly = [slice(int(a), int(b)) for a, b in spans] + [slice(len(vec) + 5 * i, len(vec) + 5 * (i + 1)) for i in range(len(road) // 5)]
    return dict(matrix=matrix, polyline_spans=poly, normalizer=norm, map_start_polyline_idx=len(roster))
