#!/usr/bin/env python3
import copy
import pathlib
import sys
import types

import numpy as np


def bind(root):
    for name, path in (("unitraj", root / "unitraj"), ("unitraj.datasets", root / "unitraj" / "datasets")):
        if name not in sys.modules:
            m = types.ModuleType(name); m.__path__ = [str(path)]; m.__package__ = name; sys.modules[name] = m


def scenario(moving=True, current=True, ratio=True):
    n = 81
    pos = np.zeros((n, 3), dtype=float)
    if moving:
        pos[:, 0] = np.linspace(0, 3, n)
    valid = np.ones(n, dtype=np.int8)
    if not ratio:
        valid[:50] = 0
    valid[20] = int(current)
    return {"tracks": {"ego": {"type": "VEHICLE", "state": {"position": pos, "valid": valid}}},
            "metadata": {"sdc_id": "ego"}}


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1]); bind(root)
    from eligibility_v1_0_0 import ego_evaluation_eligibility, training_target_eligibility
    ts = np.arange(81, dtype=np.int64) * 100000
    assert training_target_eligibility(scenario(), ts)["target_track_ids"] == ["ego"]
    assert training_target_eligibility(scenario(moving=False), ts)["target_count"] == 0
    assert training_target_eligibility(scenario(current=False), ts)["target_count"] == 0
    assert training_target_eligibility(scenario(ratio=False), ts)["target_count"] == 0
    s = scenario(moving=False, ratio=False); s["tracks"]["ego"]["state"]["position"] = s["tracks"]["ego"]["state"]["position"][:51]; s["tracks"]["ego"]["state"]["valid"] = np.ones(51, dtype=np.int8)
    assert ego_evaluation_eligibility(s, ts[:51])["eligible"]
    print("eligibility-v1.0.0-tests: PASS")
