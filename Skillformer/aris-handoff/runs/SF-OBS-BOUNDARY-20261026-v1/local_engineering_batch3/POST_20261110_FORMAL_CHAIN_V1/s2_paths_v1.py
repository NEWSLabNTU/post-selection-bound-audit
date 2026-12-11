# -*- coding: utf-8 -*-
"""sys.path for the package-1 round-2 tests (test only; 2026-11-14).

The round-2 modules import the reviewed closure (formal_data_boundary_v3/v5, formal_prefix_artifacts_v3,
formal_s6_diag_record_v1, ...), which lives in other project folders, not next to the tests. Importing this module
puts, after the tests' own folder, exactly these uploaded folders on sys.path: aris-handoff/tools, the stabilized
deploy bundle and POST_20261108_RAW_STAB_DIAG_V1. It then checks, for every frozen pin of stage v19's REVIEWED
closure, that the first file of that name on this path holds the pinned bytes, so a test can never import an
unreviewed copy of a closure module (the 241 a4_action_wire_v3 copy is not uploaded and no test imports it).
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
BATCH = ROOT / "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3"
FOLDERS = (HERE, ROOT / "aris-handoff/tools", BATCH / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
           BATCH / "POST_20261108_RAW_STAB_DIAG_V1")
NOT_IMPORTED_BY_TESTS = ("a4_action_wire_v3.py",)


def setup():
    folders = [folder for folder in FOLDERS if folder.is_dir()]
    sys.path[:0] = [str(folder) for folder in folders]
    import a4_remote_stage_v19 as stage
    checked = {}
    for name, expected in stage.REVIEWED.items():
        if name in NOT_IMPORTED_BY_TESTS or not stage._is_hex64(expected):
            continue
        first = next((folder / name for folder in folders if (folder / name).is_file()), None)
        if first is None:
            raise RuntimeError("closure file not uploaded for the tests: " + name)
        if hashlib.sha256(first.read_bytes()).hexdigest() != expected:
            raise RuntimeError("closure file shadowed by unpinned bytes: %s (%s)" % (name, first.parent))
        checked[name] = str(first.parent)
    return checked


CHECKED = setup()
