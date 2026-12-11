"""v21 gate entry: the reviewed v20 gate, unchanged, run with the v21 readback coexistence check (a4_action_coexist_v21).

Same command line as a4_action_gate_v20.py. The v20 gate file is checked against its reviewed SHA-256 before import.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_coexist_v21 as coexist  # noqa: E402  (pins and patches a4_action_common_v20 first)

coexist.require_pinned("a4_action_gate_v20.py")
import a4_action_gate_v20 as gate  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(gate.main())
