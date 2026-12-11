# -*- coding: utf-8 -*-
"""Authenticated entry for the diagnostic reruns (stage v17r, stage name `diag_rerun`).

Design: RERUN_CHAIN_DESIGN_V10_1.md (Codex design review round 10 PASS), §2, §6 and addendum v5.1 item 3 of the
time-limit amendment. v17r differs from stage v17 only in the following:
- exactly one run per spec, one of the 12 L/Q runs, `max_parallel` 1, cap exactly 57,600 s, and the attempt
  identity `a4_dr_k<k>_<run_id>` with paths derived by `rerun_identity`;
- both deadlines come from arguments (the supervisor derives them from the authenticated launch receipt); v17r
  derives neither;
- stamp-then-spawn: at each admission one paired sample (monotonic, UTC) is taken; the clock-consistency check
  and the three deadline checks are evaluated on it; a clock mismatch takes precedence (clock-evidence stop,
  `CLOCK_INCONSISTENT_NOT_SPAWNED`); otherwise a failing deadline check gives `NOT_STARTED_DEADLINE`;
- run-one refuses before any data, GPU or `training/` access if it starts more than 60 s after the stamp or a
  deadline leaves less than T + 600 s (exit 5, `SPAWN_LATE_REFUSED_BEFORE_TRAINING`); exit 5 is readmitted like
  exit 3 and counts toward `max_admissions`; a last-admission exit 5 gives `NOT_STARTED_SPAWN_LATE`;
- `batch_state.json` records both deadlines, the expiry, each admission's guard sample, its monotonic start and
  end, and its own `overdue_terminated` flag.
Admission rule (cap + 2,048 MiB), process groups, overdue handling, bounded logs and the single-run training path
are those of v17, unchanged.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

