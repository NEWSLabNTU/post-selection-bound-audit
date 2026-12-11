"""h_run_v1 forward-record format: one CSV row per forward (registration 8.3).
Shared by the forward runner (writer) and the frozen analysis (reader), so both use one definition.
Floats are written with repr() and therefore round-trip exactly."""
REC_FIELDS = ['model', 'scene_id', 'recording', 'ftype', 'draw', 'obj_rank', 'theta', 'delta', 'J_top1', 'J_minADE6']


def _j(v):
    return '' if v is None else repr(float(v))


def base_row(model, scene_id, recording, j_top1, j_minade6=None):
    return [model, scene_id, recording, 'base', 0, 0, '', '', _j(j_top1), _j(j_minade6)]


def shift_row(model, scene_id, recording, draw, obj_rank, theta, delta, j_top1, j_minade6=None):
    """draw: sampling index, 1-based; obj_rank: native rank of the shifted agent, 1..K; theta in rad; delta in m."""
    return [model, scene_id, recording, 'shift', int(draw), int(obj_rank), repr(float(theta)), repr(float(delta)), _j(j_top1), _j(j_minade6)]


def delete_row(model, scene_id, recording, position, obj_rank, j_top1, j_minade6=None):
    """position: index among the legal out agents, 1-based; obj_rank: native rank of the deleted agent, 1..K."""
    return [model, scene_id, recording, 'delete', int(position), int(obj_rank), '', '', _j(j_top1), _j(j_minade6)]
