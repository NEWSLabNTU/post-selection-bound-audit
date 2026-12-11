# -*- coding: utf-8 -*-
"""Test-only patches for the server walk of the diagnostic batch chain (never used for a registered action).

With SF_WALK_LABEL=<label> in the environment, importing this module changes, in this process only:
- the three entry names to a4_diagt_bundle_<label>, a4_diagt_task_<label>, a4_diagt_readback_<label> (so the walk's
  server roots are its own and never the real batch's);
- the per-run time limit to 60 s, so every run ends while still loading data (no training, no GPU allocation).
Every other constant, every server file and every check stays as reviewed.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v23 as c  # noqa: E402

WALK_RUN_SECONDS = 60


def apply(label):
    if not (label.isalnum() and label.islower() and len(label) <= 12):
        raise SystemExit("walk label differs")
    c.BUNDLE = "a4_diagt_bundle_" + label
    c.TASKS = {c.STAGE: "a4_diagt_task_" + label}
    c.READBACKS = {c.STAGE: "a4_diagt_readback_" + label}
    c.RUN_LIMITS = dict(c.RUN_LIMITS, seconds=WALK_RUN_SECONDS)
    return c


LABEL = os.environ.get("SF_WALK_LABEL")
if LABEL:
    apply(LABEL)
