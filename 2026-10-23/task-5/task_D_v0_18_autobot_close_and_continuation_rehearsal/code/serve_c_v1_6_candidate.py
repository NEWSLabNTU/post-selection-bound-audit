#!/usr/bin/env python3
"""Authorized isolated wiring of C v1.6; no production CLI or C file is changed."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--c-code", type=Path, required=True)
    parser.add_argument("--batch-db", type=Path, required=True)
    parser.add_argument("--endpoint", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--ledger-copy", type=Path, required=True)
    parser.add_argument("--binding", type=Path, required=True)
    parser.add_argument("--checker", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.c_code.resolve()))
    from main_controller_held_exception import ExactHeldExceptionValidator
    from thin_batch_control import serve

    held = ExactHeldExceptionValidator.approved_d_v0_12(
        database=args.ledger_copy,
        binding_path=args.binding,
        checker_module_path=args.checker,
    )
    serve(args.batch_db, args.endpoint, args.project_root, held_exception=held)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
