"""v21 runner entry: the reviewed v20 runner, unchanged, run with the v21 readback coexistence check (a4_action_coexist_v21).

Same command line as a4_action_runner_v20.py. The v20 runner file is checked against its reviewed SHA-256 before import;
its SUMMARY still records the v20 runner's own SHA, which the gate's record-result checks.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_coexist_v21 as coexist  # noqa: E402  (pins and patches a4_action_common_v20 first)

coexist.require_pinned("a4_action_runner_v20.py")
import a4_action_runner_v20 as runner  # noqa: E402


def main(argv=None, *, popen=None):
    return runner.main(argv, popen=popen)


if __name__ == "__main__":
    raise SystemExit(main())
