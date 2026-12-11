#!/usr/bin/env python3
"""Registered deviation from ScenarioNet: causal backward ego velocity."""
import numpy as np

MIN_DT_S = 0.05
MAX_DT_S = 0.15

def apply_backward_ego_velocity(result, timestamps_us):
    meta = result["metadata"]
    ego_id = meta["sdc_id"]
    state = result["tracks"][ego_id]["state"]
    pos = np.asarray(state["position"])
    valid = np.asarray(state["valid"]).astype(bool)
    ts = np.asarray(timestamps_us, dtype=np.int64)
    if len(pos) != len(ts) or len(pos) < 2:
        raise ValueError("ego position/timestamp length mismatch or fewer than two frames")
    vel = np.zeros((len(pos), 2), dtype=np.asarray(state["velocity"]).dtype)
    for i in range(1, len(pos)):
        dt = (int(ts[i]) - int(ts[i - 1])) / 1e6
        if not (MIN_DT_S <= dt <= MAX_DT_S):
            raise ValueError(f"ego velocity refuses gap at {i-1}->{i}: dt={dt}")
        if not (valid[i] and valid[i - 1]):
            raise ValueError(f"ego velocity refuses invalid pair at {i-1}->{i}")
        vel[i] = (pos[i, :2] - pos[i - 1, :2]) / dt
    vel[0] = vel[1]
    state["velocity"] = vel
    meta["ego_velocity_convention"] = {
        "method": "backward_difference_actual_timestamps",
        "first_frame": "copy_frame_1_velocity",
        "dt_bounds_seconds": [MIN_DT_S, MAX_DT_S],
        "deviation_from_scenarionet": True,
    }
    return result

def convert_nuplan_scenario(scenario, version):
    from scenarionet.converter.nuplan.utils import convert_nuplan_scenario as _standard_convert
    result = _standard_convert(scenario, version)
    ts = [int(scenario.get_time_point(i).time_us) for i in range(scenario.get_number_of_iterations())]
    return apply_backward_ego_velocity(result, ts)
