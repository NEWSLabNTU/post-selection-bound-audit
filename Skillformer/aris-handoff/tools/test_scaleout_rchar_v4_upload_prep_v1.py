"""Local-only integrity tests for the unapproved rchar-v4 tool upload bundle."""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
import unittest
from pathlib import Path


TOOLS = Path(__file__).resolve().parent
ROOT = (TOOLS.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
BATCH = ROOT / "rcharv4tools"
SCRIPT = BATCH / "control_upload.sh"
MANIFEST = BATCH / "control_upload_manifest.json"
PLAN = BATCH / "plan.json"
SOURCES = ROOT / "batch_sources_v2.json"
REMOTE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class UploadPreparationTests(unittest.TestCase):
    def test_script_embeds_exactly_every_manifest_file(self):
        manifest = json.loads(MANIFEST.read_bytes())
        text = SCRIPT.read_text(encoding="ascii")
        rows = re.findall(
            r"^receive_one (\S+) ([0-9a-f]{64}) <<'SKILLFORMER_END_OF_FILE'\n"
            r"(.*?)^SKILLFORMER_END_OF_FILE$", text, re.M | re.S)
        self.assertEqual(len(rows), 7)
        self.assertEqual([(remote, digest) for remote, digest, _ in rows],
                         [(row["remote"], row["sha256"]) for row in manifest["files"]])
        for remote, digest, payload in rows:
            name = remote.rsplit("/", 1)[1]
            raw = base64.b64decode(payload, validate=False)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest)
            self.assertEqual(raw, (TOOLS / name).read_bytes())
        self.assertLessEqual(SCRIPT.stat().st_size, 256 * 1024)

    def test_manifest_plan_and_new_sources_bind_the_same_runtime(self):
        manifest = json.loads(MANIFEST.read_bytes())
        plan = json.loads(PLAN.read_bytes())
        sources = json.loads(SOURCES.read_bytes())
        self.assertEqual(manifest["script_sha256"], sha(SCRIPT))
        self.assertEqual(manifest["plan"]["sha256"], sha(PLAN))
        self.assertEqual(plan["status"], "PREPARED_LOCAL_ONLY_NOT_APPROVED")
        self.assertIs(plan["batch_extract_authorized"], False)
        by_name = {row["name"]: row for row in plan["files"]}
        for key, name in (("worker", "formal_scaleout_remote_worker_v12.py"),
                          ("supervisor", "proc_io_supervisor_v10.py"),
                          ("receipt", "formal_parent_receipt_v4.py")):
            self.assertEqual(sources["remote_tools"][key]["path"], REMOTE + "/" + name)
            self.assertEqual(sources["remote_tools"][key]["sha256"], by_name[name]["sha256"])
        self.assertEqual(set(by_name), {
            "formal_rchar_formula_v4.py", "formal_scaleout_remote_worker_v12.py",
            "formal_scaleout_remote_worker_v11.py", "proc_io_supervisor_v10.py",
            "proc_io_supervisor_v9.py", "formal_parent_receipt_v4.py",
            "formal_parent_receipt_v3.py"})

    def test_no_old_source_file_was_replaced(self):
        self.assertEqual(sha(ROOT / "batch_sources_v1.json"),
                         "03650887d6f8fe08476bc4a34bca590bfdbbf0e9d546884795b987a6e6ecbc20")


if __name__ == "__main__":
    unittest.main(verbosity=2)
