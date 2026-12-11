"""Local unit boundary for receipt v6's restored worker API."""
from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    receipt = load("receipt_v6_unit", TOOLS / "formal_parent_receipt_v6.py")
    assert callable(receipt.run)
    assert callable(receipt.main)
    seen = {}
    original = receipt._v5._v4.run

    def fake_run(spec_path, spec_sha, output):
        seen["args"] = (spec_path, spec_sha, output)
        return {"status": "SENTINEL"}

    receipt._v5._v4.run = fake_run
    try:
        value = receipt.run("spec.json", "0" * 64, "receipt.json")
    finally:
        receipt._v5._v4.run = original
    assert value == {"status": "SENTINEL"}
    assert seen["args"] == ("spec.json", "0" * 64, "receipt.json")
    print("PASS: receipt v6 exports the exact worker-callable three-argument run API")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

