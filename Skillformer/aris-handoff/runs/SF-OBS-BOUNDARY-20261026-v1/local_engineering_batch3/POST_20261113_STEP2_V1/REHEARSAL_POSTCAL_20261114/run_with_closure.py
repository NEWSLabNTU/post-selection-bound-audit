# -*- coding: utf-8 -*-
"""Run a frozen step-2 command-line tool unchanged, with the reviewed closure folders on the import path.

Some frozen tools' own __main__ blocks put only their folder and POST_20261110_FORMAL_CHAIN_V1 on sys.path. Run
directly, they cannot import formal_data_boundary_v3 and the other closure modules. Found in the post-calibration
rehearsal on 2026-11-15: build_u_inputs_v1 and make_e_plan_v1. This launcher puts P2B, STEP2 and P1 first, calls
s2_paths_v1.setup() (the test path helper: it appends the closure folders and checks every pinned closure file's bytes),
then runs the tool as __main__ with its own arguments. The tool's bytes are not changed or copied.
usage: python -I -B run_with_closure.py <tool.py> [tool arguments ...]
"""
import runpy
import sys
from pathlib import Path

STEP2 = Path(__file__).resolve().parents[1]
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(STEP2 / "P2B"), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402
s2_paths_v1.setup()
tool = Path(sys.argv[1]).resolve()
sys.argv = [str(tool)] + sys.argv[2:]
runpy.run_path(str(tool), run_name="__main__")
