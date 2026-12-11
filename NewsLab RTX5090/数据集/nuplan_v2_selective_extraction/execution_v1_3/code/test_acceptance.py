"""Acceptance against the actual Linux extractor using fake bytes only."""
import argparse
import copy
import csv
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import signal
import stat
import struct
import subprocess
import sys
import tempfile
import time
import traceback
import unittest
from unittest import mock
import uuid
import zipfile

CODE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("extractor", CODE / "extraction_runner.py")
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


class Fixture:
    def __init__(self, root=None):
        self.root = Path(root) if root else Path(tempfile.mkdtemp(prefix="nuplan_byte_acceptance_"))
        self.root.mkdir(parents=True, exist_ok=True)
        self.zipdir = self.root / ex.SOURCES
        self.zipdir.mkdir(parents=True, exist_ok=True)
        self.members, self.archives, self.data = {}, {}, {}
        for j, name in enumerate(["train_boston", "val"]):
            rid = "2021.01.0%d.00.00.00_veh-%d" % (j + 1, j + 1)
            member = "data/cache/" + name + "/" + rid + "_00000_00010.db"
            payload = (("FAKE_NOT_A_DATABASE_" + name).encode() * 200)
            zpath = self.zipdir / ("fake_" + name + ".zip")
            with zipfile.ZipFile(zpath, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                info = zipfile.ZipInfo(member)
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o600) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, payload)
                forbidden = zipfile.ZipInfo("BLOCKED_CONFIRMATION_FAKE_BYTES.bin")
                forbidden.create_system = 3
                forbidden.external_attr = (stat.S_IFREG | 0o600) << 16
                archive.writestr(forbidden, b"DO_NOT_OPEN_THIS_MEMBER")
            with zipfile.ZipFile(zpath, "r") as archive:
                info = archive.getinfo(member)
            self.members[member] = {
                "split": "train_pool_v2" if j == 0 else "development_v2_full",
                "vehicle_day": rid[:10] + "_veh-" + rid.split("_veh-")[1],
                "recording_id": rid, "archive": name, "member_path": member,
                "uncompressed_db_bytes": str(len(payload)),
                "compressed_member_bytes": str(info.compress_size)}
            self.data[member] = payload
            self.archives[name] = {"archive": name, "zip_filename": zpath.name}
            self.refresh(name)
        self.save()

    def refresh(self, name):
        path = self.zipdir / self.archives[name]["zip_filename"]
        self.archives[name].update(expected_bytes=str(path.stat().st_size),
                                   expected_sha256=hashlib.sha256(path.read_bytes()).hexdigest())

    def save(self):
        (self.root / "fixture.json").write_text(
            json.dumps({"members": self.members, "archives": self.archives}), encoding="utf-8")

    @classmethod
    def load(cls, path):
        obj = cls.__new__(cls)
        obj.root = Path(path)
        saved = read_json(obj.root / "fixture.json")
        obj.members, obj.archives = saved["members"], saved["archives"]
        obj.zipdir = obj.root / ex.SOURCES
        obj.data = {}
        return obj

    def run(self, **kwargs):
        run_id = "20261021T150000+0800_" + uuid.uuid4().hex[:8]
        runner = ex.Runner(self.root, run_id, self.members, self.archives,
                           baseline=100.0, reserve=0, buffer=128, production=False, **kwargs)
        result = runner.execute()
        return result, self.root / ex.AUDIT / "runs" / run_id

    def outputs(self):
        root = self.root / ex.TARGET
        return list(root.rglob("*.db")) if root.exists() else []


class Acceptance(unittest.TestCase):
    def assert_gate(self, result, code):
        self.assertEqual(result["state"], "NOT_STARTED_GATE_FAILED", result)
        self.assertIn(code, result["error"])
        self.assertEqual(result["new_db_written_bytes"], 0)

    def test_01_complete_only_allowlisted_payloads_opened(self):
        f, opened = Fixture(), []
        original = zipfile.ZipFile.open
        def spy(archive, member, *args, **kwargs):
            opened.append(member.filename if isinstance(member, zipfile.ZipInfo) else member)
            return original(archive, member, *args, **kwargs)
        with mock.patch.object(zipfile.ZipFile, "open", spy):
            result, run = f.run()
        self.assertEqual(result["state"], "COMPLETED", result)
        self.assertEqual(set(opened), set(f.members))
        self.assertEqual(len(opened), len(f.members))
        for rel, payload in f.data.items():
            self.assertEqual((f.root / ex.TARGET / rel).read_bytes(), payload)
        self.assertFalse(list((f.root / ex.TARGET).rglob("*.part.*")))
        self.assertEqual(result["new_db_written_bytes"], sum(map(len, f.data.values())))
        self.assertTrue((run / "SHA256SUMS.txt").is_file())
        for line in (run / "SHA256SUMS.txt").read_text().splitlines():
            digest, relative = line.split("  ", 1)
            self.assertEqual(hashlib.sha256((run / relative).read_bytes()).hexdigest(), digest)
        report = f.root / "reports" / ("NUPLAN_V2_SELECTIVE_EXTRACTION_" + result["run_id"] + ".md")
        self.assertEqual(report.read_bytes(), (run / "REPORT.md").read_bytes())

    def test_02_last_source_hash_failure_prevents_first_member(self):
        f = Fixture()
        f.archives["val"]["expected_sha256"] = "0" * 64
        result, _ = f.run()
        self.assert_gate(result, "SOURCE_SHA256:val")
        self.assertFalse(f.outputs())
        self.assertFalse(list((f.root / ex.TARGET).rglob("*.part.*")))

    def test_03_source_size_change_prevents_extract(self):
        f = Fixture()
        f.archives["val"]["expected_bytes"] = str(int(f.archives["val"]["expected_bytes"]) + 1)
        result, _ = f.run()
        self.assert_gate(result, "SOURCE_SIZE")
        self.assertFalse(f.outputs())

    def test_04_last_central_directory_failure_prevents_first_member(self):
        f = Fixture()
        member = [p for p, row in f.members.items() if row["archive"] == "val"][0]
        zpath = f.zipdir / f.archives["val"]["zip_filename"]
        with zipfile.ZipFile(zpath, "w") as archive:
            info = zipfile.ZipInfo("NOT_THE_WHITELISTED_MEMBER.bin")
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o600) << 16
            archive.writestr(info, b"FAKE")
        f.refresh("val")
        result, _ = f.run()
        self.assert_gate(result, "CENTRAL_MEMBER_MISSING_OR_DUPLICATE")
        self.assertFalse(f.outputs())

    def test_05_duplicate_member_rejected_globally(self):
        f = Fixture()
        member = next(iter(f.members))
        name = f.members[member]["archive"]
        zpath = f.zipdir / f.archives[name]["zip_filename"]
        with zipfile.ZipFile(zpath, "a") as archive:
            info = zipfile.ZipInfo(member)
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o600) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, f.data[member])
        f.refresh(name)
        result, _ = f.run()
        self.assert_gate(result, "CENTRAL_MEMBER_MISSING_OR_DUPLICATE")
        self.assertFalse(f.outputs())

    def test_06_unknown_target_fast_stop_before_hash(self):
        f = Fixture()
        target = f.root / ex.TARGET
        target.mkdir(parents=True)
        (target / "foreign.db").write_bytes(b"LEAVE_UNCHANGED")
        result, _ = f.run()
        self.assert_gate(result, "UNKNOWN_TARGET_OR_PART")
        self.assertEqual(result["source_archive_hash_read_bytes"], 0)
        self.assertEqual((target / "foreign.db").read_bytes(), b"LEAVE_UNCHANGED")

    def test_07_unknown_partial_fast_stop(self):
        f = Fixture()
        target = f.root / ex.TARGET
        target.mkdir(parents=True)
        (target / "stranger.db.part.old").write_bytes(b"KEEP")
        result, _ = f.run()
        self.assert_gate(result, "UNKNOWN_TARGET_OR_PART")
        self.assertEqual(result["source_archive_hash_read_bytes"], 0)

    def test_08_target_symlink_rejected_without_touching_destination(self):
        f = Fixture()
        outside = Path(tempfile.mkdtemp(prefix="nuplan_fake_outside_"))
        (outside / "marker").write_bytes(b"SAFE")
        (f.root / "data/extracted").mkdir(parents=True)
        (f.root / ex.TARGET).symlink_to(outside, target_is_directory=True)
        result, _ = f.run()
        self.assertEqual(result["state"], "NOT_STARTED_GATE_FAILED")
        self.assertEqual((outside / "marker").read_bytes(), b"SAFE")
        self.assertEqual(len(list(outside.iterdir())), 1)

    def test_09_source_symlink_rejected(self):
        f = Fixture()
        zpath = f.zipdir / f.archives["train_boston"]["zip_filename"]
        backup = zpath.with_suffix(".original")
        zpath.rename(backup)
        zpath.symlink_to(backup)
        result, _ = f.run()
        self.assert_gate(result, "Too many levels")
        self.assertEqual(result["source_archive_hash_read_bytes"], 0)

    def test_10_source_hardlink_rejected(self):
        f = Fixture()
        zpath = f.zipdir / f.archives["train_boston"]["zip_filename"]
        os.link(zpath, zpath.with_suffix(".alias"))
        result, _ = f.run()
        self.assert_gate(result, "HARDLINK_REFUSED")

    def test_11_kernel_lock_precedes_every_payload_read(self):
        f = Fixture()
        tree = ex.Tree(f.root)
        lock = ex.Lock(tree, ex.AUDIT + "/target.lock").acquire()
        try:
            result, _ = f.run()
            self.assert_gate(result, "ACTIVE_TARGET_LOCK")
            self.assertEqual(result["source_archive_hash_read_bytes"], 0)
            self.assertFalse((f.root / ex.TARGET).exists())
        finally:
            lock.close()
            tree.close()

    def test_12_stale_lock_file_is_not_an_active_lock(self):
        f = Fixture()
        lockpath = f.root / ex.AUDIT / "target.lock"
        lockpath.parent.mkdir(parents=True)
        lockpath.write_bytes(b"OLD_IDENTITY_DO_NOT_TRUNCATE")
        result, _ = f.run()
        self.assertEqual(result["state"], "COMPLETED", result)
        self.assertEqual(lockpath.read_bytes(), b"OLD_IDENTITY_DO_NOT_TRUNCATE")

    def test_13_disk_shortage_fast_stop_before_hash(self):
        f = Fixture()
        def factory(*args, **kwargs):
            return ex.Guard(*args, **kwargs, free=lambda: 0)
        result, _ = f.run(guard_factory=factory)
        self.assert_gate(result, "DISK_THRESHOLD")
        self.assertEqual(result["source_archive_hash_read_bytes"], 0)
        self.assertFalse(f.outputs())

    def test_14_crc_failure_preserves_partial_and_stops_following_archive(self):
        f = Fixture()
        name = "train_boston"
        zpath = f.zipdir / f.archives[name]["zip_filename"]
        data = bytearray(zpath.read_bytes())
        offset = data.index(b"PK\x01\x02")
        data[offset + 16:offset + 20] = struct.pack("<I", 0x12345678)
        zpath.write_bytes(data)
        f.refresh(name)
        result, _ = f.run()
        self.assertEqual(result["state"], "INCOMPLETE_STOP", result)
        self.assertIn("CRC", result["error"])
        self.assertFalse(f.outputs())
        self.assertEqual(len(list((f.root / ex.TARGET).rglob("*.part.*"))), 1)

    def test_15_existing_valid_file_reused_without_mutation(self):
        f = Fixture()
        member = next(iter(f.members))
        target = f.root / ex.TARGET / member
        target.parent.mkdir(parents=True)
        target.write_bytes(f.data[member])
        before = ex.identity(target.stat())
        result, run = f.run()
        self.assertEqual(result["state"], "COMPLETED", result)
        self.assertEqual(read_json(run / "member_results.json")[member]["status"], "REUSED")
        self.assertEqual(ex.identity(target.stat()), before)

    def test_16_existing_bad_crc_not_rewritten(self):
        f = Fixture()
        member = next(iter(f.members))
        target = f.root / ex.TARGET / member
        target.parent.mkdir(parents=True)
        bad = bytes([f.data[member][0] ^ 1]) + f.data[member][1:]
        target.write_bytes(bad)
        result, _ = f.run()
        self.assert_gate(result, "EXISTING_CRC_MISMATCH")
        self.assertEqual(target.read_bytes(), bad)

    def test_17_publication_race_cannot_overwrite(self):
        f = Fixture()
        def hook(phase, runner, member):
            if phase == "before_publish":
                runner.tree.write_new(ex.TARGET + "/" + member, b"RACING_FILE_KEEP")
        result, _ = f.run(hook=hook)
        self.assertEqual(result["state"], "INCOMPLETE_STOP", result)
        self.assertIn("FileExistsError", result["error"])
        self.assertEqual(f.outputs()[0].read_bytes(), b"RACING_FILE_KEEP")
        self.assertTrue(list((f.root / ex.TARGET).rglob("*.part.*")))

    def test_18_explicit_stop_request_during_hash(self):
        f = Fixture()
        def hook(phase, runner, _):
            if phase == "hash_chunk" and not runner.tree.exists(runner.run + "/STOP_REQUEST"):
                runner.tree.write_new(runner.run + "/STOP_REQUEST", b"USER_REPORTS_IMPACT")
        result, _ = f.run(hook=hook)
        self.assert_gate(result, "EXPLICIT_TASK_STOP_REQUEST")
        self.assertFalse(f.outputs())

    def test_19_stop_after_first_chunk_preserves_partial(self):
        f = Fixture()
        def hook(phase, runner, _):
            if phase == "write_chunk":
                runner.guard.interrupted_by_signal(signal.SIGTERM, None)
        result, _ = f.run(hook=hook)
        self.assertEqual(result["state"], "INCOMPLETE_STOP", result)
        parts = list((f.root / ex.TARGET).rglob("*.part.*"))
        self.assertEqual(len(parts), 1)
        self.assertGreater(parts[0].stat().st_size, 0)
        self.assertFalse(f.outputs())

    def test_20_authorized_resume_uses_same_partial_from_start(self):
        f = Fixture()
        f.save()
        child = subprocess.run([sys.executable, "-B", str(__file__), "--interrupt-child", str(f.root)],
                               capture_output=True, text=True)
        self.assertEqual(child.returncode, 2, child.stdout + child.stderr)
        runs = sorted((f.root / ex.AUDIT / "runs").iterdir())
        old = runs[0]
        events = [json.loads(s) for s in (old / "events.jsonl").read_text().splitlines()]
        lineage = {e["part_relative_to_target"]: e for e in events if e["event"] == "member_write_start"}
        self.assertTrue(lineage)
        part = next(iter(lineage))
        original_inode = (f.root / ex.TARGET / part).stat().st_ino
        result, run = f.run(resume=lineage)
        self.assertEqual(result["state"], "COMPLETED", result)
        member = lineage[part]["member_path"]
        self.assertEqual((f.root / ex.TARGET / member).stat().st_ino, original_inode)
        self.assertEqual((f.root / ex.TARGET / member).read_bytes(), f.data[member])
        self.assertFalse((f.root / ex.TARGET / part).exists())
        self.assertIn("authorized_resume_from_start", (run / "events.jsonl").read_text())

    def test_21_live_writer_partial_refused(self):
        f = Fixture()
        member = next(iter(f.members))
        part = member + ".part.previous.123"
        path = f.root / ex.TARGET / part
        path.parent.mkdir(parents=True)
        path.write_bytes(b"OLD")
        st = path.stat()
        lineage = {part: {"member_path": member, "part_relative_to_target": part,
                    "dev": st.st_dev, "ino": st.st_ino, "process": ex.process_identity(),
                    "source_sha256": f.archives[f.members[member]["archive"]]["expected_sha256"]}}
        result, _ = f.run(resume=lineage)
        self.assert_gate(result, "RESUME_WRITER_STILL_ACTIVE")
        self.assertEqual(path.read_bytes(), b"OLD")

    def test_22_source_change_during_stream_stops_before_output(self):
        f = Fixture()
        changed = [False]
        def hook(phase, runner, name):
            if phase == "hash_chunk" and not changed[0]:
                changed[0] = True
                path = f.zipdir / f.archives[name]["zip_filename"]
                with path.open("ab") as handle:
                    handle.write(b"ALTERED")
        result, _ = f.run(hook=hook)
        self.assert_gate(result, "SOURCE_CHANGED_WHILE_HASHING")

    def test_23_unknown_unix_type_stops_not_silently_relaxed(self):
        f = Fixture()
        member = next(iter(f.members))
        name = f.members[member]["archive"]
        path = f.zipdir / f.archives[name]["zip_filename"]
        with zipfile.ZipFile(path, "w") as archive:
            info = zipfile.ZipInfo(member)
            info.create_system = 3
            info.external_attr = 0o600 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, f.data[member])
        f.refresh(name)
        result, _ = f.run()
        self.assert_gate(result, "ZIP_UNIX_FILE_TYPE_UNSPECIFIED")

    def test_24_special_zip_member_rejected(self):
        info = zipfile.ZipInfo("fake.db")
        info.create_system = 3
        info.external_attr = (stat.S_IFLNK | 0o777) << 16
        with self.assertRaisesRegex(ex.Stop, "SPECIAL"):
            ex.zip_type(info)

    def test_25_directory_zip_member_rejected(self):
        with self.assertRaisesRegex(ex.Stop, "DIRECTORY"):
            ex.zip_type(zipfile.ZipInfo("fake.db/"))

    def test_26_dos_file_type_accepted(self):
        info = zipfile.ZipInfo("fake.db")
        info.create_system, info.external_attr = 0, 0x20
        self.assertEqual(ex.zip_type(info), "DOS_REGULAR")

    def test_27_encrypted_zip_member_rejected(self):
        info = zipfile.ZipInfo("fake.db")
        info.create_system, info.external_attr, info.flag_bits = 3, (stat.S_IFREG | 0o600) << 16, 1
        with self.assertRaisesRegex(ex.Stop, "ENCRYPTED"):
            ex.zip_type(info)

    def test_28_path_escape_forms_rejected(self):
        for value in ["/absolute", "../escape", "a/../b", "a//b", "a/./b", "a\\b", "C:/escape", "x\x00y"]:
            with self.subTest(value=repr(value)), self.assertRaises(ex.Stop):
                ex.relative_parts(value)

    def test_29_buffer_cannot_exceed_eight_mib(self):
        f = Fixture()
        with self.assertRaisesRegex(ex.Stop, "BUFFER"):
            ex.Runner(f.root, "20261021T150000+0800_12345678", f.members, f.archives, 0,
                      buffer=ex.BUFFER + 1, production=False)

    def test_30_production_root_cannot_be_redirected_by_cli_config(self):
        f = Fixture()
        with self.assertRaisesRegex(ex.Stop, "PRODUCTION_ROOT"):
            ex.Runner(f.root, "20261021T150000+0800_12345678", f.members, f.archives, 0,
                      production=True)

    def guard_fixture(self):
        root = Path(tempfile.mkdtemp(prefix="nuplan_guard_acceptance_"))
        tree = ex.Tree(root)
        tree.mkdir("run")
        samples, state = [], {"clock":0, "total":1000, "wa":0}
        def snapshot():
            return {"monotonic":state["clock"], "cpu_total":state["total"], "cpu_iowait":state["wa"]}
        guard = ex.Guard(tree, "run/STOP_REQUEST", 0, 0, samples.append,
                         snapshot=snapshot, free=lambda:10**9, clock=lambda:state["clock"])
        return tree, guard, state, samples

    def test_31_three_high_intervals_trigger_stop(self):
        tree, guard, state, samples = self.guard_fixture()
        try:
            for i in range(1,4):
                state.update(clock=i*60,total=1000+i*100,wa=i*11)
                if i < 3:
                    guard.check()
                else:
                    with self.assertRaisesRegex(ex.Stop, "IOWAIT_THRESHOLD"):
                        guard.check()
            self.assertEqual(samples[-1]["consecutive_high"], 3)
        finally:
            tree.close()

    def test_32_ten_percentage_points_exactly_does_not_trigger(self):
        tree, guard, state, samples = self.guard_fixture()
        try:
            for i in range(1,4):
                state.update(clock=i*60,total=1000+i*100,wa=i*10)
                guard.check()
            self.assertEqual(samples[-1]["consecutive_high"], 0)
        finally:
            tree.close()

    def test_33_low_interval_resets_high_counter(self):
        tree, guard, state, samples = self.guard_fixture()
        try:
            for i, wa in enumerate([11,22,22,33,44],1):
                state.update(clock=i*60,total=1000+i*100,wa=wa)
                guard.check()
            self.assertEqual(samples[-1]["consecutive_high"], 2)
        finally:
            tree.close()

    def test_34_disk_budget_tracks_current_written_once(self):
        tree, guard, state, samples = self.guard_fixture()
        try:
            guard.reserve, guard.remaining, guard.current_written = 100, 500, 200
            guard.free = lambda:400
            guard.check(force=True)
            self.assertEqual(samples[-1]["needed_bytes"],400)
            guard.free = lambda:399
            with self.assertRaisesRegex(ex.Stop, "DISK_THRESHOLD"):
                guard.check(force=True)
        finally:
            tree.close()

    def test_35_priority_is_verified_not_assumed(self):
        ex.require_low_priority()
        with mock.patch.object(ex.os, "getpriority", return_value=0):
            with self.assertRaisesRegex(ex.Stop, "NICE_19"):
                ex.require_low_priority()

    def test_36_preflight_failure_does_not_claim_a_remote_command_ran(self):
        sp = importlib.util.spec_from_file_location("preflight", CODE / "preflight_capture.py")
        module = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(module)
        record, snapshot = module.classify(b"", b"Permission denied", 255, "windows")
        self.assertEqual(record["identity_file"], module.WINDOWS_IDENTITY)
        self.assertFalse(record["first_query_return_observed"])
        self.assertEqual(record["remote_execution_evidence"], "NOT_CONFIRMED")
        self.assertFalse(record["required_preflight_queries_passed"])
        self.assertIsNone(snapshot)

    def test_37_preflight_first_command_is_nvidia_smi(self):
        sp = importlib.util.spec_from_file_location("preflight", CODE / "preflight_capture.py")
        module = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(module)
        command = module.remote_command()
        self.assertEqual(command.splitlines()[0], "nvidia-smi")
        self.assertIn('if [ "$preflight_gpu_rc" -ne 0 ]; then exit', command)
        for transport, key in [("windows",module.WINDOWS_IDENTITY),("wsl",module.WSL_IDENTITY)]:
            argv, identity = module.connection(transport)
            self.assertEqual(identity, key)
            self.assertIn(key,argv)
            self.assertIn("PasswordAuthentication=no",argv)
            self.assertIn("StrictHostKeyChecking=yes",argv)

    def test_38_preflight_snapshot_does_not_approve_resource_review(self):
        sp = importlib.util.spec_from_file_location("preflight", CODE / "preflight_capture.py")
        module = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(module)
        text = (module.GPU_MARKER + "0\n" + module.BEGIN + "\n" +
                json.dumps({"required_queries_ok":True}) + "\n" + module.END).encode()
        record, snapshot = module.classify(text,b"",0,"wsl")
        self.assertTrue(record["required_preflight_queries_passed"])
        self.assertFalse(record["resource_review_approved"])
        self.assertEqual(record["identity_file"],module.WSL_IDENTITY)

    def test_39_portable_inputs_have_no_windows_paths_and_reject_tampering(self):
        sp = importlib.util.spec_from_file_location("portable", CODE / "portable_inputs.py")
        module = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(module)
        base = Path(tempfile.mkdtemp(prefix="nuplan_bundle_acceptance_"))
        source = base / "small.txt"
        source.write_bytes(b"FROZEN")
        digest, ledger = module.build(base/"bundle", [{"source":str(source),"role":"research",
              "remote_relative_path":"inputs/research/small.txt"}], {})
        manifest_raw=(base/"bundle/portable_input_manifest.json").read_text()
        self.assertNotIn("local_source_path",manifest_raw)
        self.assertNotIn(str(base),manifest_raw)
        self.assertEqual(ledger[0]["local_source_path"],str(source))
        self.assertEqual(hashlib.sha256(manifest_raw.encode()).hexdigest(),digest)
        target=base/"bundle/inputs/research/small.txt"
        target.write_bytes(b"TAMPER")
        tree=ex.Tree(base/"bundle")
        try:
            with self.assertRaisesRegex(ex.Stop,"BUNDLE_FILE_HASH"):
                ex.verify_bundle(tree,digest,require_code_location=False)
        finally:
            tree.close()

    def test_40_portable_destination_escape_and_duplicate_rejected(self):
        sp = importlib.util.spec_from_file_location("portable", CODE / "portable_inputs.py")
        module = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(module)
        base=Path(tempfile.mkdtemp(prefix="nuplan_bundle_paths_"))
        source=base/"s.txt"
        source.write_bytes(b"S")
        with self.assertRaises(module.ex.Stop):
            module.build(base/"escape",[{"source":str(source),"role":"code",
                          "remote_relative_path":"inputs/../../outside.txt"}],{})
        self.assertFalse((base/"outside.txt").exists())
        entry={"source":str(source),"role":"code","remote_relative_path":"inputs/code/s.txt"}
        with self.assertRaisesRegex(module.ex.Stop,"DUPLICATE"):
            module.build(base/"duplicate",[entry,entry],{})

    def test_41_filesystem_probe_precedes_source_hashes(self):
        f=Fixture()
        result,run=f.run()
        self.assertEqual(result["state"],"COMPLETED",result)
        records=[json.loads(line) for line in (run/"events.jsonl").read_text().splitlines()]
        names=[r["event"] for r in records]
        self.assertLess(names.index("filesystem_noreplace_probe_ok"),names.index("source_hash_start"))
        self.assertEqual((run/"fs_probe_existing.bin").read_bytes(),b"PRESERVE_PROBE")

    def test_42_failed_filesystem_probe_prevents_tb_reads(self):
        f=Fixture()
        original=ex.Tree.publish
        def unsupported(tree,source,destination):
            raise OSError(95,"OPERATION_NOT_SUPPORTED")
        with mock.patch.object(ex.Tree,"publish",unsupported):
            result,_=f.run()
        self.assert_gate(result,"OPERATION_NOT_SUPPORTED")
        self.assertEqual(result["source_archive_hash_read_bytes"],0)

    def test_43_background_monitor_samples_while_main_work_is_delayed(self):
        f=Fixture()
        state={"ticks":0}
        def snapshot():
            state["ticks"]+=1
            return {"monotonic":time.monotonic(),"cpu_total":100*state["ticks"],
                    "cpu_iowait":11*state["ticks"]}
        def factory(tree,stop,reserve,baseline,log):
            return ex.Guard(tree,stop,reserve,0,log,interval=.02,snapshot=snapshot)
        def hook(phase,runner,_):
            if phase=="hash_chunk":
                time.sleep(.25)
        result,run=f.run(guard_factory=factory,hook=hook)
        self.assert_gate(result,"RESOURCE_MONITOR_STOP")
        self.assertIn("IOWAIT",result["error"])
        self.assertEqual(result["verified_members"],0)
        records=(run/"events.jsonl").read_text()
        self.assertIn('"event": "monitor_stop"',records)

    def test_44_bootstrap_failure_has_a_report_without_starting_payload_reads(self):
        f=Fixture()
        tree=ex.Tree(f.root)
        run_id="20261021T150000+0800_abcdef12"
        run=ex.AUDIT+"/runs/"+run_id
        try:
            tree.mkdir(run)
            result=ex.write_bootstrap_failure(tree,run_id,ex.Stop("INPUT_HASH_MISMATCH"))
            self.assertEqual(result["state"],"NOT_STARTED_GATE_FAILED")
            self.assertEqual(result["db_member_writes"],0)
            self.assertTrue(tree.exists(run+"/BOOTSTRAP_REPORT.md"))
            self.assertFalse((f.root/ex.TARGET).exists())
            original=tree.read_small(run+"/BOOTSTRAP_REPORT.md")
            with self.assertRaises(FileExistsError):
                ex.write_bootstrap_failure(tree,run_id,ex.Stop("SECOND_TRY"))
            self.assertEqual(tree.read_small(run+"/BOOTSTRAP_REPORT.md"),original)
        finally:
            tree.close()

    def test_45_post_write_reporting_failure_is_not_misreported_as_not_started(self):
        f=Fixture()
        original=ex.Runner.finish
        def failure(_):
            raise OSError("SYNTHETIC_REPORT_IO_FAILURE")
        with mock.patch.object(ex.Runner,"finish",failure):
            result,run=f.run()
        self.assertEqual(result["state"],"INCOMPLETE_STOP",result)
        self.assertGreater(result["new_db_written_bytes"],0)
        self.assertFalse(result["server_report_complete"])
        self.assertTrue((run/"report_finalization_failure.json").is_file())

    def test_46_resource_intervals_report_deltas_without_double_summing_devices(self):
        tree,guard,state,samples=self.guard_fixture()
        def snapshot():
            return {"monotonic":state["clock"],"cpu_total":state["total"],"cpu_iowait":state["wa"],
                    "net":{"eth0":{"rx_bytes":state["clock"]*100,"tx_bytes":state["clock"]*50}},
                    "disks":{"fake0":[0,0,state["clock"]*2,0,0,0,state["clock"]*3]}}
        guard.snapshot=snapshot
        guard.previous=snapshot()
        try:
            state.update(clock=60,total=1100,wa=5)
            guard.check()
            interval=samples[-1]["interval"]
            self.assertEqual(interval["network"]["eth0"]["rx_bytes_per_second"],100)
            self.assertEqual(interval["disk_devices_not_summed"]["fake0"]["read_bytes_per_second"],1024)
        finally:
            tree.close()


class RecordedResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.records = []
    def addSuccess(self, test):
        super().addSuccess(test)
        self.records.append({"test": test.id(), "status": "PASS"})
    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.records.append({"test": test.id(), "status": "FAIL", "traceback":self._exc_info_to_string(err,test)})
    def addError(self, test, err):
        super().addError(test, err)
        self.records.append({"test": test.id(), "status": "ERROR", "traceback":self._exc_info_to_string(err,test)})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    parser.add_argument("--interrupt-child")
    args = parser.parse_args()
    if args.interrupt_child:
        fixture = Fixture.load(args.interrupt_child)
        def hook(phase, runner, _):
            if phase == "write_chunk":
                runner.guard.interrupted_by_signal(signal.SIGTERM, None)
        result, _ = fixture.run(hook=hook)
        print(json.dumps(result))
        return 2
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Acceptance)
    result = unittest.TextTestRunner(verbosity=2,resultclass=RecordedResult).run(suite)
    summary = {"time":ex.now(),"platform":os.uname()._asdict() if hasattr(os.uname(),"_asdict") else list(os.uname()),
               "python":sys.version,"runner_sha256":hashlib.sha256((CODE/"extraction_runner.py").read_bytes()).hexdigest(),
               "code_hashes":{name:hashlib.sha256((CODE/name).read_bytes()).hexdigest() for name in
                              ["extraction_runner.py","preflight_capture.py","portable_inputs.py","test_acceptance.py"]},
               "tests":result.testsRun,"passed":result.wasSuccessful(),"records":result.records,
               "scope":"Actual Linux core with fake ZIP payloads. No SSH or real datasets.",
               "server_filesystem_acceptance":"PENDING"}
    if args.output:
        path = Path(args.output)
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open("x",encoding="utf-8") as handle:
            json.dump(summary,handle,ensure_ascii=False,indent=2)
    return int(not result.wasSuccessful())


if __name__ == "__main__":
    raise SystemExit(main())

