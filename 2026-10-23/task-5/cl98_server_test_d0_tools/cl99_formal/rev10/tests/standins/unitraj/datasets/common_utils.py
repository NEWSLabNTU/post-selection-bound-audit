"""STAND-IN: names base_dataset imports; the read branch under test calls only is_ddp."""


def is_ddp():
    return False


def _unused(*args, **kwargs):
    raise AssertionError('preprocessing helper reached')


get_polyline_dir = find_true_segments = generate_mask = get_kalman_difficulty = get_trajectory_type = interpolate_polyline = _unused
