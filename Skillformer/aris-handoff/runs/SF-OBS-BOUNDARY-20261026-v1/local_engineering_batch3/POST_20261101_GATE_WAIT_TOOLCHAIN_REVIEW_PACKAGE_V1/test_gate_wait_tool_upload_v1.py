"""Integrity tests for the unapproved rcharv4tools03 local upload package."""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
HANDOFF = PACKAGE.parents[3]
TOOLS = HANDOFF / "tools"
SCALEOUT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
            "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
BATCH = SCALEOUT / "rcharv4tools03"
SCRIPT = BATCH / "control_upload.sh"
MANIFEST = BATCH / "control_upload_manifest.json"
PLAN = BATCH / "plan.json"
SOURCES = SCALEOUT / "batch_sources_v3.json"
REMOTE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2"
if str(PACKAGE) not in sys.path:
    sys.path.insert(0, str(PACKAGE))

import prepare_gate_wait_tool_upload_v1 as prepare


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class GateWaitToolUploadTests(unittest.TestCase):
    def test_script_embeds_all_eight_exact_source_files(self):
        manifest = json.loads(MANIFEST.read_bytes())
        text = SCRIPT.read_text(encoding="ascii")
        rows = re.findall(
            r"^receive_one (\S+) ([0-9a-f]{64}) <<'SKILLFORMER_END_OF_FILE'\n"
            r"(.*?)^SKILLFORMER_END_OF_FILE$", text, re.M | re.S)
        self.assertEqual(len(rows), 8)
        self.assertEqual([(remote, digest) for remote, digest, _ in rows],
                         [(row["remote"], row["sha256"])
                          for row in manifest["files"]])
        for remote, digest, payload in rows:
            raw = base64.b64decode(payload, validate=False)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest)
            self.assertEqual(raw, (TOOLS / remote.rsplit("/", 1)[1]).read_bytes())
        self.assertLessEqual(SCRIPT.stat().st_size, 256 * 1024)

    def test_plan_manifest_and_batch_sources_bind_new_nonoverwriting_directory(self):
        plan = json.loads(PLAN.read_bytes())
        manifest = json.loads(MANIFEST.read_bytes())
        sources = json.loads(SOURCES.read_bytes())
        self.assertEqual(plan["remote_directory"], REMOTE)
        self.assertNotEqual(plan["remote_directory"],
                            "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1")
        self.assertEqual(manifest["script_sha256"], sha(SCRIPT))
        self.assertEqual(manifest["plan"]["sha256"], sha(PLAN))
        self.assertEqual(plan["status"], "PREPARED_LOCAL_ONLY_NOT_APPROVED")
        self.assertIs(plan["batch_extract_authorized"], False)
        by_name = {row["name"]: row for row in plan["files"]}
        self.assertEqual(set(by_name), set(prepare.SOURCE_NAMES))
        for key, name in (("worker", "formal_scaleout_remote_worker_v13.py"),
                          ("supervisor", "proc_io_supervisor_v10.py"),
                          ("receipt", "formal_parent_receipt_v4.py")):
            self.assertEqual(sources["remote_tools"][key], {
                "path": REMOTE + "/" + name, "sha256": by_name[name]["sha256"]})

    def test_generator_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            batch = root / "batch"
            sources = root / "sources.json"
            result = prepare.prepare(batch, sources)
            self.assertEqual(result["script_sha256"], sha(batch / "control_upload.sh"))
            with self.assertRaisesRegex(RuntimeError, "refusing overwrite"):
                prepare.prepare(batch, sources)


if __name__ == "__main__":
    unittest.main(verbosity=2)
