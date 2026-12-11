"""Local positive/negative checks for static checker v3."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
SPEC = HERE / "V0B06_BUNDLE_VALIDATION_SPEC_V1.json"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    validator = load("static_v3_test", TOOLS / "validate_scaleout_batch_static_v3.py")
    with tempfile.TemporaryDirectory(prefix="static_v3_", dir=HERE) as temp:
        temp = Path(temp)
        good_out = temp / "good.json"
        result = validator.validate(str(SPEC), sha(SPEC), str(good_out))
        assert result["schema"] == "skillformer_scaleout_batch_static_validation_v3"
        assert result["status"] == "PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED"

        bad = json.loads(SPEC.read_bytes())
        bad["batch_sources"]["sha256"] = "0" * 64
        bad_spec = temp / "bad_spec.json"
        bad_spec.write_text(json.dumps(bad, sort_keys=True, separators=(",", ":")) + "\n",
                            encoding="utf-8")
        try:
            validator.validate(str(bad_spec), sha(bad_spec), str(temp / "bad.json"))
        except Exception as exc:
            assert "batch_sources SHA-256" in str(exc)
        else:
            raise AssertionError("wrong batch-sources SHA was accepted")
    print(json.dumps({"status": "PASS", "positive": 1, "negative": 1}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
