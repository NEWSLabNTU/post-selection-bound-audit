"""Expose the initialized-entry harness without its obsolete 21:32 wrapper."""
from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = (HERE.parent / "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
          "test_real_first8_initialized_entry_to_ssh_boundary_v8.py")
SPEC = importlib.util.spec_from_file_location("d0b03_initialized_v8_base", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load initialized-entry v8 harness")
wrapped = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(wrapped)

v7 = wrapped.v7
v5 = v7.v5
base = v7.v1
# v4 only adds a historical 21:32 assertion.  d0b03 supplies its own fixed
# 00:17 assertion, so expose the underlying real validate_plan helper.
base.exact_plan_validation = v5.v4._original_exact_plan_validation
