#!/usr/bin/env python3
"""Strict final-artifact validator for the ARIS queue wiring self-test."""

import argparse
import json
import math
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact")
    args = parser.parse_args()
    artifact = Path(args.artifact)
    data = json.loads(artifact.read_text(encoding="utf-8"))
    assert data["schema"] == "skillformer_aris_queue_selftest_v1"
    assert data["records"] == 1
    assert data["formal_experiment"] is False
    assert isinstance(data["values"], list) and len(data["values"]) == 1
    assert all(isinstance(value, (int, float)) and math.isfinite(value)
               for value in data["values"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
