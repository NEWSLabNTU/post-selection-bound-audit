# -*- coding: utf-8 -*-
"""W5b (test only; 2026-11-16): closes API_REVIEW_ATTEMPT14 NB2. The walk's W5 set every run authorization expiry to
7 days - 1 h, so its 21- and 16-row refusals came from the expiry not covering the window, not from the 7-day bound.
Here, with the REAL common v26c validate_approval (approval assembled by walk_s2ec_v1.approval_check, as executor v16c
assembles it):
  21 rows, expiry 219 h (covers the window): refused by the 7-day bound alone;
  16 rows, expiry 167.6 h (inside 7 days, covers the window): ADMITTED;
  16 rows, the same, with the user's reply 2 days old: refused (7-day bound).
DECLARED PATCH: prepare's E-det report (as test_p2b_prepare_v1 test_6). TEST ledger and TEST U sources; no server.
usage: python -I -B w5b_approval_windows_v1.py <label>
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import walk_s2ec_v1 as walk  # noqa: E402

c, bind, prep = walk.c, walk.bind, walk.prep
sys.path.insert(1, str(c.STEP2 / "P2E"))
import p2e_fixture_v1 as fx  # noqa: E402


def main(label):
    w = HERE / "test-evidence" / ("w5b_" + label)
    w.mkdir(parents=True)
    restore = fx.edet_patch(prep)
    try:
        (w / "world").mkdir()
        world = fx.World(w / "world", c.WORK)
        world.open_q2b()
        order = world.ids("Q2b")
        kind = {r["run_id"]: r["role"] for r in world.plan["segments"]["Q2b"]["rows"]}
        main_rows = [rid for rid in order if kind[rid] != "joint"]
        cases = [("x1", "rows21_expiry219h", order, fx.pin(fx.JOINT_FILE), 219, 0),
                 ("x2", "rows16_expiry167.6h", main_rows[:16], None, 167.6, 0),
                 ("x3", "rows16_expiry167.6h_reply2d", main_rows[:16], None, 167.6, 2)]
        out = {}
        for n, (short, name, rows, joint, hours, days) in enumerate(cases, 1):
            sub = w / short
            config = world.config(300 + n, "Q2b", rows, edet_inputs=fx.EDET_INPUTS, joint=joint, expires_hours=hours)
            config_pin = walk.write(sub / "config.json", config)
            bind.batch(config_pin["path"], 14400, sub / "b")
            out[name] = walk.approval_check(sub, sub / "b", config_pin, replied_days_ago=days)
            out[name]["expires_hours"] = hours
    finally:
        restore()
    walk.write(w / "W5B_RESULT.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
