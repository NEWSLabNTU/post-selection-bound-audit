from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
GENERATOR = HERE / "prepare_complete_read2_catalog_v3.py"
SOURCES = HERE / "CATALOG_SOURCES_V3.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode()


def run(sources, output):
    return subprocess.run(
        [sys.executable, "-I", "-B", str(GENERATOR),
         "--sources", str(sources), "--sources-sha256", sha(sources),
         "--out", str(output)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def write_json(path, value):
    path.write_bytes(canonical(value))


def main():
    events = []
    with tempfile.TemporaryDirectory(prefix="sf_read2_catalog_v3_") as raw:
        root = Path(raw)
        positive = run(SOURCES, root / "positive")
        assert positive.returncode == 0, positive.stderr.decode()
        catalog = json.loads((root / "positive" /
                              "READ2_COMPLETE_CATALOG_V3.json").read_bytes())
        status = json.loads((root / "positive" /
                             "CATALOG_STATUS_V3.json").read_bytes())
        assert len(catalog["parents"]) == len(catalog["receipts"]) == 352
        assert status["catalog_complete"] is True
        assert status["execution_authorized"] is False
        assert {role: status["summary"][role]["accepted"]
                for role in ("D0", "V0", "A")} == {
                    "D0": 174, "V0": 133, "A": 45}
        events.append({"case": "real_final_ledgers", "exit": 0,
                       "catalog_sha256": sha(root / "positive" /
                                                "READ2_COMPLETE_CATALOG_V3.json")})

        sources = json.loads(SOURCES.read_bytes())
        v0 = json.loads(Path(sources["ledgers"]["V0"]["path"]).read_bytes())

        unfinished = json.loads(json.dumps(v0))
        unfinished["entries"][0]["state"] = "FAILED_PRESERVED"
        unfinished_path = root / "unfinished_v0.json"
        write_json(unfinished_path, unfinished)
        unfinished_sources = json.loads(json.dumps(sources))
        unfinished_sources["ledgers"]["V0"] = {
            "path": str(unfinished_path), "sha256": sha(unfinished_path)}
        unfinished_sources_path = root / "unfinished_sources.json"
        write_json(unfinished_sources_path, unfinished_sources)
        result = run(unfinished_sources_path, root / "unfinished_out")
        assert result.returncode == 2 and b"must be ENGINEERING_ACCEPTED" in result.stderr
        events.append({"case": "unfinished_parent_refused", "exit": 2})

        wrong_receipt = json.loads(json.dumps(v0))
        wrong_receipt["entries"][0]["attempt_history"][-1]["terminal_record"][
            "sha256"] = "0" * 64
        wrong_receipt_path = root / "wrong_receipt_v0.json"
        write_json(wrong_receipt_path, wrong_receipt)
        wrong_sources = json.loads(json.dumps(sources))
        wrong_sources["ledgers"]["V0"] = {
            "path": str(wrong_receipt_path), "sha256": sha(wrong_receipt_path)}
        wrong_sources_path = root / "wrong_receipt_sources.json"
        write_json(wrong_sources_path, wrong_sources)
        result = run(wrong_sources_path, root / "wrong_receipt_out")
        assert result.returncode == 2 and b"metadata SHA differs" in result.stderr
        events.append({"case": "wrong_receipt_sha_refused", "exit": 2})

        bad_sources = json.loads(json.dumps(sources))
        bad_sources["ledgers"]["V0"]["sha256"] = "f" * 64
        bad_sources_path = root / "bad_ledger_pin_sources.json"
        write_json(bad_sources_path, bad_sources)
        result = run(bad_sources_path, root / "bad_pin_out")
        assert result.returncode == 2 and b"metadata SHA differs" in result.stderr
        events.append({"case": "wrong_ledger_sha_refused", "exit": 2})

    evidence = HERE / "test-evidence" / "RC3_FINAL_V2"
    evidence.mkdir(parents=True, exist_ok=False)
    result = {"schema": "skillformer_complete_read2_catalog_v3_test_result",
              "status": "PASS", "events": events,
              "real_policy_modified": False,
              "server_connected": False,
              "numeric_arrays_read": False}
    (evidence / "TEST_RESULT_V3.json").write_bytes(canonical(result))
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
