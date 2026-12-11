#!/usr/bin/env python3
"""Tiny artifact producer for the ARIS queue wiring self-test."""

import argparse
import json
import math
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=False)
    payload = {
        "schema": "skillformer_aris_queue_selftest_v1",
        "records": 1,
        "values": [0.0],
        "formal_experiment": False,
    }
    if not all(math.isfinite(value) for value in payload["values"]):
        raise RuntimeError("non-finite self-test value")
    temporary = output.with_suffix(output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
