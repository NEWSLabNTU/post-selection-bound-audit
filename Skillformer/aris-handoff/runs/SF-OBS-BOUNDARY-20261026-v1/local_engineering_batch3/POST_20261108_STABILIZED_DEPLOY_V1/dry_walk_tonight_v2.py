"""(v2: asserts the PASS / LAUNCHED outcomes explicitly.)
Walk tonight's real final plans and real-format approvals through the v20 gate and runner on a copy of
the live policy; only SSH Popen is injected. Checks expiry, margins and scope texts with the values that
will be used for real. No network, no live policy write.
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_stabilized_chain_v5 as t  # noqa: E402  (binds chain v20 and the fixtures)
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

c = t.c
B = HERE / "TONIGHT_BINDINGS_V1"
TEXTS = json.loads((B / "APPROVAL_TEXTS_V1.json").read_bytes())
APPROVAL_EXPIRES_LOCAL = datetime(2026, 11, 8, 10, 0, tzinfo=timezone.utc)
OFFSET = -160


def real_approval(case, text):
    case.approval.update(
        user_approval_verbatim=text, expires_at=APPROVAL_EXPIRES_LOCAL.isoformat(),
        server_expires_at=(APPROVAL_EXPIRES_LOCAL + timedelta(seconds=OFFSET)).isoformat(),
        clock_measurement={"path": str((HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/"
                                                       "CLOCK_MEASURE_ATTEMPT1/clock_measurement.json").resolve()),
                           "sha256": "b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a"})
    minutes = -(-(c.action_seconds(case.plan) + 2 + 330) // 60)
    case.approval[c.QUIET] = max(60, minutes)  # the gate also requires at least 60 minutes


def main():
    work = HERE / "test-evidence" / ("W%03x" % (time.time_ns() % 0xfff))
    work.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    upload = c.json_pin({"path": str((B / "UPLOAD_FINAL_V1.json").resolve()), "sha256": c.sha(B / "UPLOAD_FINAL_V1.json")})
    launch = c.json_pin({"path": str((B / "RAW_LAUNCH_FINAL_V1.json").resolve()),
                         "sha256": c.sha(B / "RAW_LAUNCH_FINAL_V1.json")})
    results = {}
    with patch.object(t.template, "c", c):
        up = t.Case(work / "up", live, upload)
        real_approval(up, TEXTS["upload"])
        up.open()
        row, _ = up.exercise(t.upload_result)
        results["upload"] = row["status"]
        task = t.Case(work / "rt", up.policy.read_bytes(), launch)
        real_approval(task, TEXTS["raw_launch"])
        task.open()
        row, _ = task.exercise(t.recording_launch_result)
        results["raw_launch"] = row["status"]
        missing = t.Case(work / "ms", up.policy.read_bytes(), launch)  # storage scope removed: must refuse
        real_approval(missing, TEXTS["raw_launch"].split(" server prefix storage")[0])
        missing.open(expected=2)
        results["launch_without_storage_scope_refused"] = True
    assert c.LIVE_POLICY.read_bytes() == live
    assert results["upload"] == "PASS" and results["raw_launch"] == "LAUNCHED", results  # explicit outcomes
    results.update(status="PASS_DRY_WALK", live_policy_sha256=digest(live), work=str(work))
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
